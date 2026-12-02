"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt.
Deterministic: the same label every run. Python 3.13 standard library only.
"""

import os

ENTRY = "WARNING: This human runs on coffee, complains about being tired, and will stay up late anyway."
OUTPUT_PATH = "/output/entry.txt"


def get_entry():
    """Return the one-line warning label."""
    return ENTRY


def write_entry(path=OUTPUT_PATH):
    """Validate the label against the gate and write it to path."""
    text = get_entry()
    words = text.split()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert len(words) <= 25, "entry must be at most 25 words"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def main():
    text = write_entry()
    print(f"Wrote {len(text)} chars, {len(text.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
