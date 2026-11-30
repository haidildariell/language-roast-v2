#!/usr/bin/env python3
"""One-line language roast entry for make.fun.

Writes exactly one roast line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when testing locally). Stdlib only, no network, fully deterministic.
"""

import os

LINE = (
    "Bash lets a one-line script run flawlessly for a year, "
    "then you add one space and it deletes your home directory "
    "like a librarian with a shredder."
)


def validate_line(line):
    """Return the entry line, stripped of any trailing newline.

    The bounty requires 1-160 UTF-8 characters of non-whitespace text;
    anything outside that range is a hard error, never silently trimmed.
    """
    cleaned = line.rstrip("\n")
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(
            "entry line must be 1-160 characters, got %d" % len(cleaned)
        )
    if not cleaned.strip():
        raise ValueError("entry line must not be only whitespace")
    return cleaned


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate_line(LINE))


if __name__ == "__main__":
    main()
