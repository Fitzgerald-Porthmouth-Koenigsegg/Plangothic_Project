"""Insert or replace the generated Plangothic download table in release notes."""

from __future__ import annotations

import argparse
from pathlib import Path

START_MARKER = "<!-- plangothic-downloads:start -->"
END_MARKER = "<!-- plangothic-downloads:end -->"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--current-body", type=Path, required=True)
    parser.add_argument("--block-file", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def update_notes(current: str, block: str) -> str:
    block = block.strip()
    if (
        not block.startswith(START_MARKER)
        or not block.endswith(END_MARKER)
        or block.count(START_MARKER) != 1
        or block.count(END_MARKER) != 1
    ):
        raise ValueError("Invalid download block")
    if START_MARKER not in current and END_MARKER not in current:
        return (current.rstrip() + "\n\n" if current.strip() else "") + block + "\n"
    if (
        current.count(START_MARKER) != 1
        or current.count(END_MARKER) != 1
        or current.index(START_MARKER) > current.index(END_MARKER)
    ):
        raise ValueError("Invalid download markers in release notes")
    start = current.index(START_MARKER)
    end = current.index(END_MARKER) + len(END_MARKER)
    return current[:start] + block + current[end:]


def main() -> None:
    args = parse_args()
    current = args.current_body.read_text(encoding="utf-8")
    block = args.block_file.read_text(encoding="utf-8")
    args.output.write_text(update_notes(current, block), encoding="utf-8")


if __name__ == "__main__":
    main()
