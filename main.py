#!/usr/bin/env python3
"""Write the one-line review entry to /output/entry.txt."""

import os

# Arc: January's gym resolve slips into a February vending-machine
# friendship, until March becomes the month both sides agree to forget.
ENTRY = "2026: I joined a gym in January, befriended the vending machine by February, and now we both pretend March never happened."


def validate(text):
    """Check the entry is 1-200 chars, non-blank, single-line, valid UTF-8."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without internal newlines")
    text.encode("utf-8").decode("utf-8")
    return True


def main():
    validate(ENTRY)
    content = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(content)


if __name__ == "__main__":
    main()
