"""Compute a stable fingerprint for every file that affects font build output."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from outputs import FONT_FILES, check_files

BUILD_INPUT_PATHS = (
    "sources/Plangothic-Regular.7z",
    "tools/optimize_glyph.py",
    "tools/convert_font.py",
    "tools/build-fonts/build_fonts.py",
    "tools/build-fonts/generate_weights.py",
    "tools/build-fonts/outputs.py",
    "tools/build-fonts/provenance.py",
    "tools/build-fonts/requirements.txt",
    ".github/workflows/build-fonts.yml",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def compute_input_provenance(repo_root: Path, archive: Path | None = None) -> dict[str, object]:
    repo_root = repo_root.resolve()
    entries: list[dict[str, object]] = []

    for relative in BUILD_INPUT_PATHS:
        path = archive if archive and relative == BUILD_INPUT_PATHS[0] else repo_root / relative
        if not path.is_file():
            raise FileNotFoundError(f"Missing build input: {path}")
        entries.append(
            {
                "path": relative,
                "size": path.stat().st_size,
                "sha256": sha256(path),
            }
        )

    fingerprint = hashlib.sha256()
    for entry in entries:
        fingerprint.update(str(entry["path"]).encode("utf-8"))
        fingerprint.update(b"\0")
        fingerprint.update(str(entry["sha256"]).encode("ascii"))
        fingerprint.update(b"\n")

    return {
        "fingerprint": fingerprint.hexdigest(),
        "files": entries,
    }


def verify_build(root: Path, expected: str, allow_mismatch: bool = False) -> str:
    info = json.loads((root / "build-info/build-info.json").read_text(encoding="utf-8"))
    source = info["source"]
    check_files(root / "fonts", FONT_FILES)
    files = {item["path"]: item for item in info["files"]}
    if len(files) != len(info["files"]) or set(files) != {"fonts/" + name for name in FONT_FILES}:
        raise ValueError("Build manifest does not match the expected font files")
    for name, item in files.items():
        path = root / name
        if path.stat().st_size != item["size"] or sha256(path) != item["sha256"]:
            raise ValueError(f"Font verification failed: {name}")

    if source["input_fingerprint"] != expected or source.get("simplify", 0.5) != 0.5:
        if not allow_mismatch:
            raise ValueError(
                "Build inputs differ from the selected release. Rebuild the selected ref."
            )
        print("::warning::Build inputs differ from the selected source.")
    return source["commit_sha"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path.cwd())
    parser.add_argument("--json", action="store_true", help="Print the complete provenance object")
    parser.add_argument(
        "--verify", type=Path, help="Check a build snapshot and print its source commit"
    )
    parser.add_argument("--allow-input-mismatch", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    provenance = compute_input_provenance(args.repo_root)
    if args.verify:
        print(verify_build(args.verify, provenance["fingerprint"], args.allow_input_mismatch))
    elif args.json:
        print(json.dumps(provenance, ensure_ascii=False, indent=2))
    else:
        print(provenance["fingerprint"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
