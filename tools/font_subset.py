"""Subset a font by Unicode ranges, literal text or a UTF-8 file."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from fontTools.ttLib import TTFont


def unicode_ranges(value: str) -> str:
    if value == "*":
        return value
    items = re.split(r"[,\s]+", value.strip().upper().replace("U+", ""))
    for item in items:
        if not re.fullmatch(r"(?:0X)?[0-9A-F]{1,6}(?:-(?:0X)?[0-9A-F]{1,6})?", item):
            raise argparse.ArgumentTypeError(f"Invalid Unicode range: {item}")
        start, _, end = item.partition("-")
        if not int(start, 16) <= int(end or start, 16) <= 0x10FFFF:
            raise argparse.ArgumentTypeError(f"Invalid Unicode range: {item}")
    return ",".join(items).replace("0X", "")


def subset(args: argparse.Namespace) -> Path:
    source = args.font_file
    if not args.unicodes and not args.text and not args.text_file:
        raise ValueError("Specify --unicodes, --text or --text-file")
    if args.text_file:
        with args.text_file.open(encoding="utf-8-sig") as stream:
            if not stream.read(1):
                raise ValueError("Empty text file")

    with TTFont(source, lazy=True) as font:
        sfnt = "otf" if font.sfntVersion == "OTTO" else "ttf"
        default_format = font.flavor or sfnt

    fmt = args.flavor or (args.output.suffix[1:].lower() if args.output else default_format)
    output = args.output or source.with_name(f"{source.stem}_subset.{fmt}")
    if fmt not in (sfnt, "woff", "woff2") or output.suffix.lower() != f".{fmt}":
        raise ValueError(f"Incompatible output format: {output}")
    for path in (source, args.text_file):
        if path and (
            output.resolve() == path.resolve() or (output.exists() and output.samefile(path))
        ):
            raise ValueError(f"Output would overwrite an input: {path}")

    command = [
        sys.executable,
        "-m",
        "fontTools.subset",
        str(source.resolve()),
        "--notdef-outline",
        "--notdef-glyph",
    ]
    if args.unicodes:
        command.append(f"--unicodes={args.unicodes}")
    if args.text:
        command.append(f"--text={args.text}")
    if args.text_file:
        command.append(f"--text-file={args.text_file}")
    if fmt != sfnt:
        command.append(f"--flavor={fmt}")
    if args.layout_features is not None:
        command.append(f"--layout-features={args.layout_features}")

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as directory:
        generated = Path(directory) / output.name
        subprocess.run([*command, f"--output-file={generated}"], check=True)
        with TTFont(generated) as result:
            if not result.getBestCmap():
                raise ValueError("No requested characters were found in the font")
        generated.replace(output)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font_file", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("-f", "--flavor", choices=("woff", "woff2"))
    parser.add_argument(
        "-u", "--unicodes", type=unicode_ranges, help="For example U+4E00-U+9FFF,U+20000"
    )
    parser.add_argument("-t", "--text")
    parser.add_argument("--text-file", type=Path)
    parser.add_argument("--layout-features")
    args = parser.parse_args()
    try:
        output = subset(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    print(f"Generated {output} ({output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
