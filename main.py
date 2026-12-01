"""Standup Alibi Sprint entry.

Writes one original one-line excuse for missing the morning standup
to /output/entry.txt. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "I missed standup because my lift turned into an escape room at 8:55 "
    "and I spent the morning solving riddles with a stranger called Dave "
    "until the fire brigade freed us."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify(text: str) -> None:
    """Gate check: UTF-8 text, 1-180 characters, not only whitespace."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main() -> None:
    verify(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
