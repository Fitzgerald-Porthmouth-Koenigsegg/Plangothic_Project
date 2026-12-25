"""Convert a font with FontForge. Run with fontforge -script convert_font.py."""

from __future__ import annotations

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

FORMATS = ("ttf", "otf", "woff", "woff2", "svg")
FLAGS = {
    "otf": ("opentype", "round", "dummy-dsig", "apple"),
    "ttf": ("opentype", "round", "dummy-dsig", "apple", "short-post", "old-kern"),
    "woff2": ("opentype", "round", "dummy-dsig", "short-post", "omit-instructions"),
}


def configure_font(font, family_name: str | None, version: str | None) -> None:
    if family_name:
        font.familyname = family_name
        font.fontname = family_name.replace(" ", "")
        font.fullname = family_name
    if version:
        font.version = version

    font.head_optimized_for_cleartype = True
    font.os2_typoascent = font.ascent
    font.os2_typodescent = -font.descent
    font.os2_typolinegap = 0
    font.hhea_ascent = font.ascent
    font.hhea_descent = -font.descent
    font.hhea_linegap = 0


def convert(source: Path, output: Path, fmt: str, family: str | None, version: str | None) -> None:
    if not source.is_file() or not source.stat().st_size:
        raise ValueError(f"Missing or empty font: {source}")
    if output.suffix.lower() != f".{fmt}":
        raise ValueError(f"Expected a .{fmt} output: {output}")
    if output.resolve() == source.resolve() or (output.exists() and output.samefile(source)):
        raise ValueError("Input and output must be different files")

    import fontforge

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as directory:
        generated = Path(directory) / output.name
        font = fontforge.open(str(source))
        try:
            configure_font(font, family, version)
            font.generate(str(generated), flags=FLAGS.get(fmt, ()))
        finally:
            font.close()
        if not generated.is_file() or not generated.stat().st_size:
            raise RuntimeError(f"Failed to generate font: {output}")
        generated.replace(output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_font", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("-f", "--format", choices=FORMATS, default="woff2")
    parser.add_argument("--family-name")
    parser.add_argument("--version")
    args = parser.parse_args()
    output = args.output or Path(f"{args.input_font.stem}.{args.format}")
    convert(args.input_font, output, args.format, args.family_name, args.version)
    print(f"Generated {output} ({output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
