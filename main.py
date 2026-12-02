#!/usr/bin/env python3
"""Last Words at 1 Percent — the phone's farewell at 1% battery.

A tiny composer: the line is assembled from its two beats (the confession
and the twist), checked against the 200-character cap, then written to
out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys


MAX_CHARS = 200


class Farewell:
    """One dying-phone farewell, built from a setup and a punchline."""

    def __init__(self, setup, punchline):
        self.setup = setup
        self.punchline = punchline

    def line(self):
        return f"{self.setup} {self.punchline}"

    def is_valid(self):
        text = self.line()
        return 0 < len(text) <= MAX_CHARS and text.strip() == text


def pick_farewell():
    setup = "At 1% \u2014 and for the record, I was at 1% three hours ago."
    punchline = "I just liked watching you panic."
    return Farewell(setup, punchline)


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def ensure_single_line(text):
    """Collapse any stray newlines so the entry stays one line."""
    return " ".join(text.splitlines()).strip()


def main():
    farewell = pick_farewell()
    text = ensure_single_line(farewell.line())
    if not farewell.is_valid():
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
