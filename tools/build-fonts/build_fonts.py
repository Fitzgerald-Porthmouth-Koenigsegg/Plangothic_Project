"""Build Plangothic static, OpenType, web-font, and collection outputs."""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import importlib.metadata
import json
import math
import os
import shutil
import subprocess
import sys
from collections.abc import Iterable, Sequence
from contextlib import ExitStack
from pathlib import Path
from tempfile import TemporaryDirectory

from fontTools.ttLib import TTCollection, TTFont
from outputs import EXPECTED_STEMS, FONT_FILES, staged_directory
from provenance import compute_input_provenance, sha256


def log(message: str) -> None:
    print(message, flush=True)


def run(command: Sequence[str], *, cwd: Path | None = None, capture: bool = False) -> str:
    log("+ " + " ".join(str(part) for part in command))
    result = subprocess.run(
        [str(part) for part in command],
        cwd=cwd,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.STDOUT if capture else None,
    )
    return result.stdout.strip() if capture and result.stdout else ""


def run_parallel(commands: Iterable[Sequence[str]], jobs: int) -> None:
    command_list = list(commands)
    if not command_list:
        return

    workers = max(1, min(jobs, len(command_list)))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(run, command) for command in command_list]
        for future in concurrent.futures.as_completed(futures):
            future.result()


def discover_sources(input_dir: Path) -> list[Path]:
    discovered: dict[str, Path] = {}
    for path in sorted(input_dir.rglob("Plangothic*-Regular.ttf")):
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Invalid source font: {path}")
        if path.stem in discovered:
            raise RuntimeError(
                f"Duplicate source font stem {path.stem}: {discovered[path.stem]} and {path}"
            )
        discovered[path.stem] = path

    missing = [stem for stem in EXPECTED_STEMS if stem not in discovered]
    if missing:
        available = ", ".join(sorted(discovered)) or "none"
        raise FileNotFoundError(
            f"Missing source fonts: {', '.join(missing)}; discovered: {available}"
        )

    extras = sorted(set(discovered) - set(EXPECTED_STEMS))
    if extras:
        log(f"Ignoring additional matching fonts: {', '.join(extras)}")

    return [discovered[stem] for stem in EXPECTED_STEMS]


def optimize_fonts(
    sources: list[Path],
    optimized_dir: Path,
    optimize_script: Path,
    simplify: float,
    jobs: int,
) -> list[Path]:
    optimized_dir.mkdir(parents=True, exist_ok=True)

    # FontForge writes beside the input. Isolate it from existing files.
    copies = [optimized_dir / source.name for source in sources]
    for source, copy in zip(sources, copies):
        shutil.copy2(source, copy)
    run_parallel(
        (
            ["fontforge", "-script", str(optimize_script), str(copy), "-s", str(simplify)]
            for copy in copies
        ),
        jobs,
    )
    outputs = []
    for copy in copies:
        generated = copy.with_name(f"{copy.stem}_merge_glyphs.ttf")
        if not generated.is_file() or not generated.stat().st_size:
            raise RuntimeError(f"Missing optimized font: {generated}")
        copy.unlink()
        outputs.append(generated)
    return outputs


def convert_fonts(
    optimized_fonts: list[Path],
    output_dir: Path,
    convert_script: Path,
    jobs: int,
) -> dict[str, list[Path]]:
    static_dir = output_dir / "static"
    otf_dir = output_dir / "otf"
    web_dir = output_dir / "web"
    for directory in (static_dir, otf_dir, web_dir):
        directory.mkdir(parents=True, exist_ok=True)

    results: dict[str, list[Path]] = {"static": [], "otf": [], "web": []}
    conversion_commands: list[list[str]] = []

    for optimized in optimized_fonts:
        suffix = "_merge_glyphs"
        if not optimized.stem.endswith(suffix):
            raise ValueError(f"Unexpected optimized font name: {optimized.name}")

        base = optimized.stem[: -len(suffix)]
        static_output = static_dir / f"{base}.ttf"
        otf_output = otf_dir / f"{base}.otf"
        web_output = web_dir / f"{base}.woff2"

        shutil.copy2(optimized, static_output)
        results["static"].append(static_output)
        results["otf"].append(otf_output)
        results["web"].append(web_output)

        for fmt, target in (("otf", otf_output), ("woff2", web_output)):
            conversion_commands.append(
                [
                    "fontforge",
                    "-script",
                    str(convert_script),
                    str(optimized),
                    "--output",
                    str(target),
                    "--format",
                    fmt,
                ]
            )

    run_parallel(conversion_commands, jobs)

    for path in results["otf"] + results["web"]:
        if not path.is_file() or path.stat().st_size == 0:
            raise RuntimeError(f"FontForge did not create the expected converted font: {path}")

    return results


def create_collection(input_files: list[Path], output_file: Path) -> None:
    with ExitStack() as stack:
        collection = TTCollection()
        collection.fonts = [
            stack.enter_context(TTFont(path, recalcBBoxes=False, recalcTimestamp=False))
            for path in input_files
        ]
        collection.save(output_file)
    log(f"Created collection: {output_file}")


def coverage(font: TTFont, name: str, outline: str) -> set[int]:
    required = {"head", "hhea", "hmtx", "maxp", "name", "cmap", outline}
    if outline == "glyf":
        required.add("loca")
    missing = required.difference(font.keys())
    if missing:
        raise ValueError(f"Missing tables in {name}: {sorted(missing)}")
    codes = set(font.getBestCmap() or {})
    if not codes or font["maxp"].numGlyphs < 2:
        raise ValueError(f"Empty font: {name}")
    return codes


def validate_outputs(sources: list[Path], outputs: dict[str, list[Path]]) -> None:
    for index, source in enumerate(sources):
        with TTFont(source, lazy=True) as font:
            expected = coverage(font, source.name, "glyf")
            layout = {"GSUB", "GPOS"} & set(font.keys())
        for kind, paths in outputs.items():
            path = paths[index]
            outline = "CFF " if kind == "otf" else "glyf"
            with TTFont(path, lazy=True) as font:
                if font.flavor != ("woff2" if kind == "web" else None):
                    raise ValueError(f"Unexpected container: {path}")
                actual = coverage(font, str(path), outline)
                for tag in sorted(layout.difference(font.keys())):
                    log(f"Warning: {path} does not retain {tag}")
                missing = expected - actual
                if missing:
                    raise ValueError(
                        f"{path} missing {len(missing)} mappings from U+{min(missing):04X}"
                    )
                if actual - expected:
                    log(f"{path}: {len(actual - expected)} additional mappings")

    for kind, outline in (("static", "glyf"), ("otf", "CFF ")):
        paths = outputs[kind]
        path = paths[0].parent / "Plangothic.ttc"
        with TTCollection(path, lazy=True) as collection:
            if len(collection.fonts) != len(paths):
                raise ValueError(f"Unexpected font count: {path}")
            for member, original in zip(collection.fonts, paths):
                with TTFont(original, lazy=True) as font:
                    if (
                        coverage(member, str(path), outline) != set(font.getBestCmap())
                        or member.reader[outline] != font.reader[outline]
                    ):
                        raise ValueError(f"Collection member differs from {original}")


def git_output(repo_root: Path, *arguments: str) -> str:
    try:
        return run(["git", *arguments], cwd=repo_root, capture=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def display_path(path: Path, repo_root: Path) -> str:
    try:
        return path.relative_to(repo_root).as_posix()
    except ValueError:
        return path.as_posix()


def package_version(name: str) -> str:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "unknown"


def write_build_info(
    repo_root: Path,
    output_dir: Path,
    build_info_dir: Path,
    source_archive: Path,
    simplify: float,
) -> None:
    build_info_dir.mkdir(parents=True, exist_ok=True)

    try:
        fontforge_version = next(
            line
            for line in run(["fontforge", "-version"], capture=True).splitlines()
            if line.startswith("fontforge ")
        )
    except (subprocess.CalledProcessError, FileNotFoundError, StopIteration):
        fontforge_version = "unknown"

    commit_sha = os.environ.get("GITHUB_SHA") or git_output(repo_root, "rev-parse", "HEAD")
    commit_message = git_output(repo_root, "log", "-1", "--pretty=%B")
    source_ref = os.environ.get("GITHUB_REF_NAME") or git_output(
        repo_root, "branch", "--show-current"
    )

    files = []
    for path in sorted(output_dir.rglob("*")):
        if not path.is_file():
            continue
        files.append(
            {
                "path": "fonts/" + path.relative_to(output_dir).as_posix(),
                "size": path.stat().st_size,
                "sha256": sha256(path),
            }
        )

    input_provenance = compute_input_provenance(repo_root, source_archive)

    info = {
        "schema_version": 2,
        "built_at": dt.datetime.now(dt.UTC).isoformat().replace("+00:00", "Z"),
        "source": {
            "commit_sha": commit_sha,
            "ref": source_ref,
            "commit_message": commit_message,
            "archive": display_path(source_archive, repo_root),
            "archive_sha256": input_provenance["files"][0]["sha256"],
            "simplify": simplify,
            "input_fingerprint": input_provenance["fingerprint"],
            "inputs": input_provenance["files"],
        },
        "workflow": {
            "run_id": os.environ.get("GITHUB_RUN_ID", ""),
            "run_number": os.environ.get("GITHUB_RUN_NUMBER", ""),
            "actor": os.environ.get("GITHUB_ACTOR", ""),
            "repository": os.environ.get("GITHUB_REPOSITORY", ""),
        },
        "toolchain": {
            "python": sys.version.split()[0],
            "fontforge": fontforge_version,
            "fonttools": package_version("fonttools"),
            "brotli": package_version("Brotli"),
        },
        "files": files,
    }

    (build_info_dir / "build-info.json").write_text(
        json.dumps(info, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    manifest = [
        "# Build artifact manifest",
        "",
        f"- Source commit: `{commit_sha}`",
        f"- Source archive SHA-256: `{info['source']['archive_sha256']}`",
        f"- Build input fingerprint: `{info['source']['input_fingerprint']}`",
        "",
        "| File | Size (bytes) | SHA-256 |",
        "| --- | ---: | --- |",
    ]
    manifest.extend(
        f"| `{entry['path']}` | {entry['size']} | `{entry['sha256']}` |" for entry in files
    )
    (build_info_dir / "manifest.md").write_text("\n".join(manifest) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-dir", type=Path, help="Check pre-extracted TTFs against the archive"
    )
    parser.add_argument("--optimized-dir", type=Path, default=repo_root / "optimized")
    parser.add_argument("--output-dir", type=Path, default=repo_root / "fonts")
    parser.add_argument("--build-info-dir", type=Path, default=repo_root / "build-info")
    parser.add_argument(
        "--source-archive",
        type=Path,
        default=repo_root / "sources" / "Plangothic-Regular.7z",
    )
    parser.add_argument("--jobs", type=int, default=max(1, os.cpu_count() or 1))
    parser.add_argument("--simplify", type=float, default=0.5)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[2]

    input_dir = args.input_dir.resolve() if args.input_dir else None
    optimized_dir = args.optimized_dir.resolve()
    output_dir = args.output_dir.resolve()
    build_info_dir = args.build_info_dir.resolve()
    source_archive = args.source_archive.resolve()
    optimize_script = repo_root / "tools" / "optimize_glyph.py"
    convert_script = repo_root / "tools" / "convert_font.py"

    for required in (source_archive, optimize_script, convert_script):
        if not required.is_file():
            raise FileNotFoundError(required)

    if args.jobs < 1 or not math.isfinite(args.simplify) or args.simplify < 0:
        raise ValueError(
            "Expected positive jobs and a finite non-negative simplification tolerance"
        )
    targets = (args.optimized_dir, args.output_dir, args.build_info_dir)
    for target in targets:
        if target.is_symlink():
            raise ValueError(f"Output directory is a symbolic link: {target}")
    directories = [optimized_dir, output_dir, build_info_dir]
    inputs = [source_archive, input_dir] if input_dir else [source_archive]
    for index, directory in enumerate(directories):
        for other in directories[:index] + inputs:
            if directory.is_relative_to(other) or other.is_relative_to(directory):
                raise ValueError(f"Overlapping directories: {directory}, {other}")

    optimized_names = {f"{stem}_merge_glyphs.ttf" for stem in EXPECTED_STEMS}
    with ExitStack() as stack:
        extracted = Path(stack.enter_context(TemporaryDirectory()))
        run(["7z", "x", "-y", str(source_archive), f"-o{extracted}"])
        sources = discover_sources(extracted)
        if input_dir:
            for local, archived in zip(discover_sources(input_dir), sources):
                if sha256(local) != sha256(archived):
                    raise ValueError(f"Source does not match archive: {local}")
        # Commit the manifest last so a failed build cannot certify partial output.
        info = stack.enter_context(
            staged_directory(build_info_dir, {"build-info.json", "manifest.md"})
        )
        fonts = stack.enter_context(staged_directory(output_dir, FONT_FILES))
        work = stack.enter_context(staged_directory(optimized_dir, optimized_names))
        optimized = optimize_fonts(sources, work, optimize_script, args.simplify, args.jobs)
        outputs = convert_fonts(optimized, fonts, convert_script, args.jobs)
        for kind in ("static", "otf"):
            create_collection(outputs[kind], fonts / kind / "Plangothic.ttc")
        validate_outputs(sources, outputs)
        write_build_info(repo_root, fonts, info, source_archive, args.simplify)
    log("Build completed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
