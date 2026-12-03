"""One-line office joke entry for make.fun.

Writes a single original office joke to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic, stdlib only.
"""

import os
from pathlib import Path

JOKE = (
    "I accepted a 'quick sync' with no agenda, 45 minutes "
    "\u2014 that's not a meeting, that's a hostage situation with snacks."
)


def write_entry(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")
    return entry_path


def main():
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
