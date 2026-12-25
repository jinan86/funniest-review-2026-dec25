"""Funniest One-Line Review of Your Own Life in 2026.

Writes the final one-line entry text to /output/entry.txt
(falling back to ./entry.txt if /output is not writable).
"""

import os

ENTRY = (
    "2026: I joined a gym in January, befriended the vending machine "
    "by February, and now we both pretend March never happened."
)


def validate(text):
    """Check the entry satisfies the competition constraints."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    # Must be valid UTF-8 (round-trip check).
    text.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline inside)")
    return True


def main():
    validate(ENTRY)
    payload = ENTRY + "\n"
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
