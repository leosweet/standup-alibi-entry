#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single hand-written one-line excuse for missing the morning
standup to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR / $OUTPUT_DIR).

The excuse below was written by hand in this build session: a smart
fridge holding its owner hostage over terms and conditions is specific,
concrete, and lands its twist in one breath.
"""

import os
import sys

# The entry: one sentence, written by hand for this competition.
ENTRY = (
    "My smart fridge locked me out of the kitchen until I accepted "
    "its new terms and conditions, so I missed standup negotiating "
    "with an appliance."
)


def output_dir() -> str:
    """Sandbox output dir: MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 180) or not text.strip():
        print(f"entry must be 1-180 non-blank chars, got {len(text)}", file=sys.stderr)
        return 1
    # Gate requires a single-line entry: reject any newline in the text.
    if "\n" in text or "\r" in text:
        print("entry must be a single line, no newlines allowed", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exact bytes, no trailing newline: the gate counts characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
