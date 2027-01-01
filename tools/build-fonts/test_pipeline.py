"""Regression tests for local builds and release packaging."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from build_fonts import discover_sources
from generate_weights import exclusion_reason
from outputs import EXPECTED_STEMS, FONT_FILES, check_files, staged_directory
from package_release import safe_component
from provenance import sha256, verify_build
from update_release_notes import END_MARKER, START_MARKER, update_notes


class PipelineTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_duplicate_source(self):
        for stem in EXPECTED_STEMS:
            (self.root / f"{stem}.ttf").write_bytes(b"test")
        first, _ = discover_sources(self.root)
        nested = self.root / "nested"
        nested.mkdir()
        (nested / first.name).write_bytes(b"test")
        with self.assertRaises(RuntimeError):
            discover_sources(self.root)

    def test_unrelated_files_are_preserved(self):
        keep = self.root / "keep"
        keep.write_bytes(b"original")
        with self.assertRaises(ValueError), staged_directory(self.root, {"font.ttf"}):
            self.fail("Unexpected output directory accepted")
        self.assertEqual(keep.read_bytes(), b"original")

    def test_partial_build_preserves_previous_files(self):
        dest = self.root / "output"
        dest.mkdir()
        (dest / "one").write_bytes(b"old")
        with self.assertRaises(ValueError), staged_directory(dest, {"one", "two"}) as tmp:
            (tmp / "one").write_bytes(b"new")
        self.assertEqual((dest / "one").read_bytes(), b"old")

    def test_empty_output(self):
        (self.root / "empty").touch()
        with self.assertRaises(ValueError):
            check_files(self.root, {"empty"})

    def test_manifest_and_manual_override(self):
        entries = []
        for name in FONT_FILES:
            path = self.root / "fonts" / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(b"ok")
            entries.append({"path": f"fonts/{name}", "sha256": sha256(path), "size": 2})
        info = {
            "source": {"commit_sha": "abc", "input_fingerprint": "old", "simplify": 0.5},
            "files": entries,
        }
        manifest = self.root / "build-info/build-info.json"
        manifest.parent.mkdir()
        manifest.write_text(json.dumps(info), encoding="utf-8")
        self.assertEqual(verify_build(self.root, "old"), "abc")
        with self.assertRaises(ValueError):
            verify_build(self.root, "new")
        self.assertEqual(verify_build(self.root, "new", True), "abc")
        path.write_bytes(b"no")
        with self.assertRaises(ValueError):
            verify_build(self.root, "new", True)

    def test_invalid_versions(self):
        for value in ("../release", "a\nb", " v1", "-h", ""):
            with self.subTest(value=value), self.assertRaises(ValueError):
                safe_component(value, "version")

    def test_notes_are_idempotent(self):
        block = f"{START_MARKER}\nDownloads\n{END_MARKER}"
        body = "    Example\n\n" + block + "\nFooter"
        self.assertEqual(update_notes(body, block), body)
        self.assertEqual(update_notes(update_notes("", block), block), block + "\n")
        for invalid in (START_MARKER, END_MARKER, END_MARKER + START_MARKER, block * 2):
            with self.assertRaises(ValueError):
                update_notes(invalid, block)

    def test_unicode_exclusion_rules(self):
        self.assertEqual(exclusion_reason(0x0000), "category_Cc")
        self.assertEqual(exclusion_reason(0x200B), "category_Cf")
        self.assertEqual(exclusion_reason(0x0020), "category_Zs")
        self.assertEqual(exclusion_reason(0x2400), "symbol_for")
        self.assertEqual(exclusion_reason(0x00A6), "symbol_other")
        self.assertEqual(exclusion_reason(0x1D800), "symbol_other")
        self.assertEqual(exclusion_reason(0x0558), "undefined")
        self.assertIsNone(exclusion_reason(0x2E80))
        self.assertIsNone(exclusion_reason(0x2FF0))
        self.assertIsNone(exclusion_reason(0x31D2))
        self.assertIsNone(exclusion_reason(0x4E00))
        self.assertIn("static/Plangothic-Bold.ttc", FONT_FILES)
        self.assertIn("otf/PlangothicP2-Light.otf", FONT_FILES)
        self.assertIn("web/PlangothicP1-SemiBold.woff2", FONT_FILES)
