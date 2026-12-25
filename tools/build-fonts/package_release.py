"""Create Plangothic release archives from the generated build branch."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote

from outputs import FONT_FILES, check_files, staged_directory
from provenance import sha256
from update_release_notes import END_MARKER, START_MARKER

PACKAGE_DIRS = {
    "OTF": "otf",
    "Static": "static",
    "Web": "web",
}


def safe_component(value: str, label: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._+-]*", value):
        raise ValueError(
            f"Invalid {label}: {value!r}; use letters, digits, dot, underscore, plus, or hyphen"
        )
    return value


def create_archives(dist_dir: Path, package_dir: Path) -> list[Path]:
    archive_base = dist_dir / package_dir.name
    zip_path = Path(
        shutil.make_archive(
            str(archive_base),
            "zip",
            root_dir=dist_dir,
            base_dir=package_dir.name,
        )
    )
    seven_zip_path = Path(f"{archive_base}.7z")
    subprocess.run(
        ["7z", "a", "-t7z", "-mx=9", str(seven_zip_path), package_dir.name],
        cwd=dist_dir,
        check=True,
    )
    return [seven_zip_path, zip_path]


def write_download_links(
    dist_dir: Path,
    repository: str,
    font_name: str,
    version: str,
) -> None:
    base_url = f"https://github.com/{repository}/releases/download/{quote(version, safe='')}"
    lines = [
        START_MARKER,
        "### 下载链接 / Downloads",
        "",
        "| Package | 7z | zip |",
        "| --- | --- | --- |",
    ]

    for package_name in ("Super", "Static", "OTF", "Web"):
        base = f"{font_name}-{package_name}-{version}"
        seven_zip = quote(f"{base}.7z", safe="")
        zip_name = quote(f"{base}.zip", safe="")
        lines.append(
            f"| {package_name} | [📦 Download]({base_url}/{seven_zip}) | "
            f"[📦 Download]({base_url}/{zip_name}) |"
        )

    lines.extend([END_MARKER, ""])
    (dist_dir / "download-links.md").write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fonts-dir", type=Path, required=True)
    parser.add_argument("--dist-dir", type=Path, required=True)
    parser.add_argument("--font-name", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--repository", required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    fonts_dir = args.fonts_dir.resolve()
    destination = args.dist_dir.absolute()
    font_name = safe_component(args.font_name, "font name")
    version = safe_component(args.version, "version")

    check_files(fonts_dir, FONT_FILES)
    if destination.resolve().is_relative_to(fonts_dir) or fonts_dir.is_relative_to(
        destination.resolve()
    ):
        raise ValueError("Package and font directories overlap")

    packages = {**PACKAGE_DIRS, "Super": ""}
    expected = {"SHA256SUMS.txt", "download-links.md"}
    expected.update(Path(name).name for name in FONT_FILES if name.endswith(".ttf"))
    for kind, folder in packages.items():
        base = f"{font_name}-{kind}-{version}"
        expected.update({base + ".zip", base + ".7z"})
        for name in FONT_FILES:
            if not folder or name.startswith(folder + "/"):
                expected.add(f"{base}/{Path(name).name if folder else name}")

    with staged_directory(destination, expected) as dist:
        assets = []
        for kind, folder in packages.items():
            package = dist / f"{font_name}-{kind}-{version}"
            shutil.copytree(fonts_dir / folder, package)
            assets.extend(create_archives(dist, package))
        for font in sorted((fonts_dir / "static").glob("*.ttf")):
            assets.append(Path(shutil.copy2(font, dist / font.name)))

        lines = [f"{sha256(path)}  {path.name}\n" for path in sorted(assets)]
        (dist / "SHA256SUMS.txt").write_text("".join(lines), encoding="utf-8")
        write_download_links(dist, args.repository, font_name, version)

    print(f"Generated {len(assets)} assets in {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
