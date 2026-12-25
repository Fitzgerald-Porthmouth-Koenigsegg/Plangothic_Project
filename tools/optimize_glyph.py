#!/usr/bin/env python3
"""Optimize glyph outlines in a font using FontForge.

Usage:
    fontforge -script optimize_glyph.py input.ttf --simplify 0.5

The optimized font is written beside the input file with a
``_merge_glyphs`` suffix.
"""

from __future__ import annotations

import argparse
import logging
import sys
import time
from pathlib import Path
from typing import Any

try:
    import fontforge
except ModuleNotFoundError:
    fontforge = None


LOGGER = logging.getLogger(__name__)
OUTPUT_SUFFIX = "_merge_glyphs"
PROGRESS_INTERVAL = 0.2


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def format_duration(seconds: float) -> str:
    """Format a duration for progress output."""
    if seconds < 60:
        return f"{seconds:.1f}s"
    if seconds < 3600:
        return f"{seconds / 60:.1f}m"
    return f"{seconds / 3600:.1f}h"


def get_glyph_info(glyph: Any) -> str:
    """Return a stable identifier for a glyph."""
    try:
        if glyph.unicode != -1:
            return f"U+{glyph.unicode:04X}"
    except (AttributeError, TypeError, ValueError):
        pass
    return str(glyph.glyphname)


def unlink_references(glyph: Any) -> None:
    """Expand references before applying outline operations."""
    try:
        if glyph.references:
            try:
                glyph.unlinkReferences()
            except (AttributeError, TypeError):
                glyph.unlink()
    except (AttributeError, TypeError):
        # Preserve the existing behavior for glyphs without reference support.
        return


def process_line_endpoints(glyph: Any) -> None:
    """Mark nearly horizontal or vertical adjacent points as corners."""
    for contour in glyph.foreground:
        previous_point = None
        for point in contour:
            if previous_point is not None and (
                abs(point.x - previous_point.x) < 0.1
                or abs(point.y - previous_point.y) < 0.1
            ):
                point.type = fontforge.splineCorner
                previous_point.type = fontforge.splineCorner
            previous_point = point


def optimize_glyph(glyph: Any, simplify_tolerance: float) -> None:
    """Apply the established outline optimization sequence to one glyph.

    The operation order is intentionally kept compatible with the existing
    build. Changes to this sequence should be validated against generated fonts.
    """
    unlink_references(glyph)

    glyph.simplify(0.1, ("mergelines", "choosehv"), 0.1, 0.1, 0)
    process_line_endpoints(glyph)

    glyph.simplify(
        simplify_tolerance,
        ("mergelines", "smoothcurves", "removesingletonpoints"),
        0.3,
        0,
        0.5,
    )
    glyph.canonicalContours()
    glyph.canonicalStart()
    glyph.removeOverlap()
    glyph.correctDirection()
    glyph.simplify(
        simplify_tolerance,
        ("mergelines", "smoothcurves"),
        0.3,
        0,
        0.5,
    )
    glyph.round()
    glyph.autoHint()

    # Keep the legacy extension stage unchanged until output comparisons
    # establish which operations can safely be removed.
    glyph.simplify(
        0.5,
        ("mergelines", "smoothcurves", "choosehv", "removesingletonpoints"),
        0.3,
        0,
        0.5,
    )
    glyph.width = int(round(glyph.width / 10.0) * 10)
    glyph.balance()
    glyph.autoHint()

    glyph.simplify(
        0,
        ("setstarttoextremum", "removesingletonpoints", "forcelines"),
    )
    glyph.cluster(0.5)
    glyph.removeOverlap()
    glyph.removePosSub("*")
    glyph.round()


def build_output_path(input_path: Path) -> Path:
    """Return the output path while preserving the source extension."""
    return input_path.with_name(
        f"{input_path.stem}{OUTPUT_SUFFIX}{input_path.suffix}"
    )


def process_font(input_path: Path, simplify_tolerance: float) -> Path:
    """Optimize every glyph and write the resulting font."""
    if fontforge is None:
        raise RuntimeError(
            "FontForge's Python module is unavailable; run this script with FontForge."
        )
    if not input_path.is_file():
        raise FileNotFoundError(f"Font file not found: {input_path}")

    LOGGER.info("Opening font: %s", input_path)
    font = fontforge.open(str(input_path))

    try:
        glyphs = list(font.glyphs())
        total = len(glyphs)
        if not total:
            raise RuntimeError(f"No glyphs found in font: {input_path}")

        LOGGER.info("Processing %d glyphs.", total)
        started_at = time.monotonic()
        last_update = started_at

        for index, glyph in enumerate(glyphs, start=1):
            glyph_info = get_glyph_info(glyph)
            try:
                optimize_glyph(glyph, simplify_tolerance)
            except Exception as exc:
                raise RuntimeError(
                    f"Failed to process glyph {glyph_info} ({index}/{total})."
                ) from exc

            now = time.monotonic()
            if now - last_update >= PROGRESS_INTERVAL or index == total:
                elapsed = now - started_at
                rate = index / elapsed if elapsed > 0 else 0
                remaining = (total - index) / rate if rate > 0 else 0
                progress = index / total
                bar_length = 30
                filled = int(bar_length * progress)
                bar = "#" * filled + "-" * (bar_length - filled)
                print(
                    f"\rProgress ({index}/{total}): [{bar}] "
                    f"{progress:.1%} | elapsed {format_duration(elapsed)} "
                    f"| remaining {format_duration(remaining)} "
                    f"| current {glyph_info}",
                    end="",
                    flush=True,
                )
                last_update = now

        elapsed = time.monotonic() - started_at
        print(
            f"\nProcessed {total} glyphs in {format_duration(elapsed)}.",
            flush=True,
        )

        output_path = build_output_path(input_path)
        LOGGER.info("Writing optimized font: %s", output_path)
        font.generate(
            str(output_path),
            flags=("opentype", "round", "dummy-dsig", "apple"),
        )
        LOGGER.info("Font written successfully: %s", output_path)
        return output_path
    finally:
        font.close()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font_file", type=Path, help="Input font file")
    parser.add_argument(
        "-s",
        "--simplify",
        type=float,
        default=0.5,
        help="Outline simplification tolerance (default: 0.5)",
    )
    args = parser.parse_args(argv)
    if args.simplify < 0:
        parser.error("--simplify must be zero or greater")
    return args


def main(argv: list[str] | None = None) -> int:
    configure_logging()
    args = parse_args(argv)

    try:
        LOGGER.info("Using simplification tolerance: %s", args.simplify)
        output_path = process_font(args.font_file, args.simplify)
    except Exception:
        LOGGER.exception("Font optimization failed.")
        return 1

    LOGGER.info("Font optimization completed: %s", output_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
