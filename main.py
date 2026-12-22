#!/usr/bin/env python3
"""The Strangest Gift Tag entry.

Writes the final gift-tag text to /output/entry.txt.
"""

import os

TEXT = "To: Dave. From: The geese. Keep the bread coming and we'll forget what we saw by the pond."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Gate check: the entry must be 1-120 characters before anything
    # is written, so a bad edit fails loudly instead of shipping.
    if not 1 <= len(TEXT) <= 120:
        raise ValueError(f"entry text length {len(TEXT)} outside 1-120")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write via a file descriptor opened with the final mode, then
    # chmod anyway so a pre-existing file cannot keep a wider mode.
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
