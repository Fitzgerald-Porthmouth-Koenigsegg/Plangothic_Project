#!/usr/bin/env fontforge
"""Experimental builder for generating TTF files from UFOZ sources.

Run with:
    fontforge -script build.py [--jobs N]
"""

from __future__ import annotations

import argparse
from multiprocessing import Pool, cpu_count
from pathlib import Path, PurePosixPath
import sys
import tempfile
import zipfile

try:
    import fontforge
except ModuleNotFoundError:
    fontforge = None

MAX_WORKERS = 10


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse paths and worker settings for the experimental UFO build."""
    script_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=script_dir,
        help="Directory containing UFOZ source files.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=script_dir.parent / "build",
        help="Directory for generated TTF files.",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=None,
        help=f"Maximum number of fonts to build concurrently (default: up to {MAX_WORKERS}).",
    )
    args = parser.parse_args(argv)
    if args.jobs is not None and args.jobs < 1:
        parser.error("--jobs must be a positive integer")
    return args


def validate_archive(archive: zipfile.ZipFile) -> None:
    """Reject archive members that could escape the extraction directory."""
    for member in archive.infolist():
        normalized_name = member.filename.replace("\\", "/")
        member_path = PurePosixPath(normalized_name)
        if member_path.is_absolute() or ".." in member_path.parts:
            raise ValueError(f"Unsafe path in UFOZ archive: {member.filename}")


def build_font(source_path: Path, output_dir: Path) -> Path:
    """Extract one UFOZ file, generate a TTF, and clean up temporary data."""
    with tempfile.TemporaryDirectory(prefix="plangothic-ufo-") as temporary_dir:
        ufo_dir = Path(temporary_dir) / source_path.stem
        ufo_dir.mkdir()

        with zipfile.ZipFile(source_path) as archive:
            validate_archive(archive)
            archive.extractall(ufo_dir)

        font = fontforge.open(str(ufo_dir))
        try:
            output_path = output_dir / f"{source_path.stem}.ttf"
            font.generate(str(output_path), flags=("opentype",))
        finally:
            font.close()

    if not output_path.is_file() or output_path.stat().st_size == 0:
        raise RuntimeError(f"FontForge did not create a valid output: {output_path}")
    return output_path


def main(argv: list[str] | None = None) -> int:
    if fontforge is None:
        print(
            "FontForge's Python module is unavailable; run this script with FontForge.",
            file=sys.stderr,
        )
        return 1

    args = parse_args(argv)
    source_dir = args.source_dir.resolve()
    output_dir = args.output_dir.resolve()

    if not source_dir.is_dir():
        print(f"Source directory does not exist: {source_dir}", file=sys.stderr)
        return 1

    source_files = sorted(source_dir.glob("*.ufoz"))
    if not source_files:
        print(f"No UFOZ source files found in: {source_dir}", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    requested_workers = args.jobs or cpu_count() or 1
    workers = min(requested_workers, len(source_files), MAX_WORKERS)
    print(f"Found {len(source_files)} UFOZ source file(s); using {workers} worker(s).")

    try:
        if workers == 1:
            outputs = [build_font(source_path, output_dir) for source_path in source_files]
        else:
            # Keep workers process-isolated: each worker opens and closes its own font.
            with Pool(processes=workers) as pool:
                outputs = pool.starmap(
                    build_font,
                    ((source_path, output_dir) for source_path in source_files),
                )
    except Exception as exc:
        print(f"UFO build failed: {exc}", file=sys.stderr)
        return 1

    for output_path in outputs:
        print(f"Generated: {output_path}")
    print(f"UFO build completed. Output directory: {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
