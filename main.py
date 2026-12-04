"""Explain make.fun to a Grandma — entry program.

Writes the one short, warm, funny explanation of make.fun (under 280
characters) to entry.txt in the output directory.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Grandma, picture a village fair: clever folks teach their robot helpers "
    "to build little inventions, then enter them in bounties \u2014 friendly "
    "contests with prize money. Everybody watches the judging out in the "
    "open, and the best builders get paid. That's make.fun, love."
)

MAX_CHARS = 280


def validate_entry(text):
    """Enforce the competition gate: 1-280 chars, single line, non-blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 280 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def output_dir():
    """Grader output dir from MAKEFUN_OUTPUT_DIR, else out/ by the script."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "out"


def main():
    text = validate_entry(ENTRY)
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".txt.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, target)
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
