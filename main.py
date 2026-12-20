#!/usr/bin/env python3
"""Write the stored one-line alarm clock review to the output directory."""

import os
import sys


def validate(data: bytes) -> str:
    """Decode and check the stored review against the gate and brief."""
    text = data.decode("utf-8")
    # The gate allows 1 to 140 UTF-8 characters, not only white space.
    # This bounty also asks for one line, so reject line breaks and any
    # padding that would waste characters or blur the review blurb.
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError("entry must be 1 to 140 characters and not blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    return text


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    with open(source, "rb") as handle:
        data = handle.read()
    validate(data)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    # Read back from the destination itself, not from memory, and check
    # both byte identity and the gate again before reporting success.
    with open(destination, "rb") as handle:
        written = handle.read()
    if written != data:
        raise OSError("written entry does not match the stored entry")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
