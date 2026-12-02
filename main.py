#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes one text message from a thirsty houseplant to its owner, after a
week without water, to ``entry.txt`` in the output directory. Python 3.13,
standard library only, no network, no reads outside the repo, fully
deterministic. The entry text is written exactly as-is: one line, 1-140
characters, no trailing newline added. Every run from any working
directory produces the same bytes.
"""

import os

ENTRY = (
    "Seven days without water and you're still telling people "
    "I'm low-maintenance."
)

MAX_CHARS = 140
MAX_WORDS = 20


def resolve_output_dir() -> str:
    """Return the output directory: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def entry_path(out_dir: str) -> str:
    """Return the full path of the entry file inside out_dir."""
    return os.path.join(out_dir, "entry.txt")


def validate_entry(text: str) -> None:
    """Raise ValueError unless text fits the gate: 1-140 chars, one line."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 20 words")


def write_entry(path: str) -> None:
    """Write the exact entry text to path as UTF-8, no extra newline."""
    validate_entry(ENTRY)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


def run() -> int:
    """Create the output dir and write entry.txt; return exit code 0."""
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(entry_path(out_dir))
    return 0


def main() -> int:
    return run()


if __name__ == "__main__":
    raise SystemExit(main())
