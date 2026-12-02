"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words as its battery hits 1% to entry.txt.
"""

import os

ENTRY = "At 1% \u2014 and for the record, I was at 1% three hours ago. I just liked watching you panic."

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters, got {len(ENTRY)}")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back check failed: written file does not match ENTRY")

    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
