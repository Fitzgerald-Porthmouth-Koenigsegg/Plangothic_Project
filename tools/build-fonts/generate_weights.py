"""Generate additional font weights with InkGrow while skipping excluded glyphs."""

from __future__ import annotations

import argparse
import collections
import json
import os
import sys
import time
from dataclasses import asdict
from pathlib import Path

import unicodedata2 as ud
from fontTools import unicodedata as ftu
from fontTools.ttLib import TTFont

EXCLUDED_CATEGORIES = frozenset({"Cc", "Cf", "Zs", "Zl", "Zp"})
COMMON_SCRIPTS = frozenset({"Zyyy", "Zinh"})
EXCLUDED_SO_SCRIPTS = frozenset({"Sgnw"})
EXCLUDED_GLYPH_NAMES = frozenset({".notdef"})
HEI_PRESETS = ("hei-light", "hei-medium", "hei-semibold", "hei-bold")


def exclusion_reason(codepoint: int) -> str | None:
    """Return a reason key when a Unicode codepoint should skip bolding."""
    char = chr(codepoint)
    category = ud.category(char)
    if category == "Cn":
        return "undefined"
    if "SYMBOL FOR" in ud.name(char, ""):
        return "symbol_for"
    if category in EXCLUDED_CATEGORIES:
        return f"category_{category}"
    if category == "So":
        script = ftu.script(codepoint)
        extensions = set(ftu.script_extension(codepoint))
        if (script in COMMON_SCRIPTS and extensions <= COMMON_SCRIPTS) or script in EXCLUDED_SO_SCRIPTS:
            return "symbol_other"
    return None


def select_glyphs_to_bold(font: TTFont) -> tuple[list[str], dict[str, object]]:
    """Select glyph names to process based on cmap Unicode properties."""
    cmap = font.getBestCmap() or {}
    glyph_order = list(font.getGlyphOrder())
    glyph_to_cps: dict[str, list[int]] = collections.defaultdict(list)
    for cp, glyph_name in cmap.items():
        glyph_to_cps[glyph_name].append(cp)

    selected: list[str] = []
    excluded_glyphs = 0
    excluded_reasons: collections.Counter[str] = collections.Counter()
    reason_samples: dict[str, list[str]] = collections.defaultdict(list)

    for glyph_name in glyph_order:
        if glyph_name in EXCLUDED_GLYPH_NAMES:
            excluded_glyphs += 1
            excluded_reasons["notdef"] += 1
            if len(reason_samples["notdef"]) < 5:
                reason_samples["notdef"].append(glyph_name)
            continue

        codepoints = glyph_to_cps.get(glyph_name)
        if not codepoints:
            selected.append(glyph_name)
            continue

        reasons = [exclusion_reason(cp) for cp in codepoints]
        if all(reason is not None for reason in reasons):
            primary_reason = str(reasons[0])
            excluded_glyphs += 1
            excluded_reasons[primary_reason] += 1
            if len(reason_samples[primary_reason]) < 5:
                cp = codepoints[0]
                reason_samples[primary_reason].append(f"U+{cp:04X}")
            continue

        selected.append(glyph_name)

    report: dict[str, object] = {
        "unicode_version": ud.unidata_version,
        "total_glyphs": len(glyph_order),
        "selected_glyphs": len(selected),
        "excluded_glyphs": excluded_glyphs,
        "excluded_by_reason": dict(sorted(excluded_reasons.items())),
        "samples": dict(sorted(reason_samples.items())),
    }
    return selected, report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Source static TTF path")
    parser.add_argument("--output", type=Path, help="Output TTF path (required unless --dry-run)")
    parser.add_argument("--preset", choices=HEI_PRESETS, default="hei-bold")
    parser.add_argument("--jobs", type=int, default=max(1, os.cpu_count() or 1))
    parser.add_argument("--dry-run", action="store_true", help="Inspect exclusions without building")
    parser.add_argument("--report", type=Path, help="Write JSON summary report to this path")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not args.dry_run and args.output is None:
        raise ValueError("--output is required unless --dry-run is specified")
    if args.jobs < 1:
        raise ValueError("--jobs must be a positive integer")
    if not args.input.is_file():
        raise FileNotFoundError(f"Source font not found: {args.input}")

    with TTFont(args.input, lazy=True) as font:
        selected, filter_report = select_glyphs_to_bold(font)

    summary: dict[str, object] = {
        "input": str(args.input),
        "preset": args.preset,
        "filter": filter_report,
    }

    if args.dry_run:
        output_text = json.dumps(summary, ensure_ascii=False, indent=2)
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(output_text + "\n", encoding="utf-8")
        print(output_text)
        return 0

    from inkgrow.bolden import BoldParams
    from inkgrow.font import build_bold
    from inkgrow.presets import PRESETS

    preset_cfg = PRESETS[args.preset]
    params = BoldParams(**dict(preset_cfg["params"]))
    weight = int(preset_cfg["weight"])
    style = str(preset_cfg["style"])
    rename = bool(preset_cfg["rename"])

    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    stats = build_bold(
        str(args.input),
        str(args.output),
        params,
        jobs=args.jobs,
        names=selected,
        rename=rename,
        weight=weight,
        style=style,
    )
    elapsed = time.perf_counter() - started
    summary["output"] = str(args.output)
    summary["style"] = style
    summary["weight"] = weight
    summary["elapsed_seconds"] = round(elapsed, 2)
    summary["build_stats"] = stats.as_dict()

    output_text = json.dumps(summary, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output_text + "\n", encoding="utf-8")
    print(output_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
