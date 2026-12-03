"""One-line office joke entry for make.fun.

Writes a single original office joke to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic, stdlib only.
"""

import os
from pathlib import Path

JOKE = (
    "I joined a 'quick sync' with no agenda \u2014 45 minutes later, "
    "that's not a meeting, it's a hostage situation with snacks."
)

MAX_CHARS = 200


def write_entry(output_dir: Path) -> Path:
    # Self-check the kit gate (1-200 chars, single line) before writing,
    # so a future joke edit fails loudly instead of silently screening out.
    if not 1 <= len(JOKE) <= MAX_CHARS or "\n" in JOKE:
        raise ValueError(f"joke must be 1-{MAX_CHARS} chars on one line, got {len(JOKE)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE, encoding="utf-8")
    print(f"{JOKE} ({len(JOKE)} chars)")
    return entry_path


def main():
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
