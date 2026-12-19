#!/usr/bin/env python3
"""Write the one-line entry for the make.fun Worst Advice bounty."""
import os
from pathlib import Path

LINE = (
    "'Just thumbs-up the group chat,' my sister said. "
    "I thumbs-upped a surgery, a baby name, and my own intervention."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    # The input directory is accepted for harness compatibility; the
    # confessional line is fixed and needs no input data.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the exact bytes written.
    (target / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
