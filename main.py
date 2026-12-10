#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

A program whose whole job is to produce ONE funny line about the moment a
phone dies at 1% battery, and write it to /output/entry.txt.

The line is assembled from two beats -- the setup (the dying phone, the
half-typed text) and the punchline (the turn) -- then validated against the
competition gate (UTF-8, one line, 1-140 characters) before it is written.
Pure standard library; deterministic: the same line every run.
"""

import sys
from pathlib import Path

# --- The joke, beat by beat ---------------------------------------------
# Beat 1 (setup): the universally lived-in moment -- phone at 1%, a text
# half typed. "almost there" is the message everyone has sent while a
# phone was dying, which is exactly why the turn can land on it.
SETUP = "My phone died at 1% while I typed 'almost there'"
# Beat 2 (turn): the message froze mid-send, so to everyone waiting, the
# sender is now stuck in that state forever. The "almost" becomes
# permanent -- the panic resolves into a life sentence of almost-arriving.
PUNCHLINE = "so to everyone I know, I am now permanently almost there."

# The em dash is the hinge: everything before it is the moment, everything
# after it is the consequence. No padding words before the punchline.
JOKE = f"{SETUP} \u2014 {PUNCHLINE}"

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def build_joke() -> str:
    """Assemble the line from its two beats and validate the gate."""
    line = JOKE.strip()
    if not line:
        raise ValueError("joke is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"joke is {len(line)} chars, over the 140 limit")
    return line


def self_test() -> int:
    """Print the line with its length and gate verdict; exit 0 if valid."""
    line = build_joke()
    print(f"chars: {len(line)} / {MAX_CHARS}")
    print(f"lines: {line.count(chr(10)) + 1}")
    print(line)
    print("gate: PASS")
    return 0


def main() -> None:
    line = build_joke()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    main()


if __name__ == "__main__":
    main()
