"""Expected build files and safe publication of generated directories."""

from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

EXPECTED_STEMS = ("PlangothicP1-Regular", "PlangothicP2-Regular")
FONT_FILES = {
    f"{folder}/{stem}.{extension}"
    for folder, extension in (("static", "ttf"), ("otf", "otf"), ("web", "woff2"))
    for stem in EXPECTED_STEMS
} | {"static/Plangothic.ttc", "otf/Plangothic.ttc"}


def check_files(root: Path, expected: set[str], *, complete: bool = True) -> None:
    if root.is_symlink() or (root.exists() and not root.is_dir()):
        raise ValueError(f"Expected a regular directory: {root}")
    actual = set()
    directories = {p.as_posix() for name in expected for p in Path(name).parents}
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            raise ValueError(f"Unexpected symbolic link: {path}")
        if path.is_dir() and name in directories:
            continue
        if not path.is_file() or name not in expected:
            raise ValueError(f"Unexpected output path: {path}")
        if complete and not path.stat().st_size:
            raise ValueError(f"Empty file: {path}")
        actual.add(name)
    if complete and actual != expected:
        raise ValueError(f"Missing files in {root}: {sorted(expected - actual)}")


@contextmanager
def staged_directory(destination: Path, expected: set[str]):
    """Only replace known files after generation and validation succeed."""
    check_files(destination, expected, complete=False)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as tmp:
        stage = Path(tmp)
        yield stage
        check_files(stage, expected)
        for name in sorted(expected):
            target = destination / name
            target.parent.mkdir(parents=True, exist_ok=True)
            (stage / name).replace(target)
