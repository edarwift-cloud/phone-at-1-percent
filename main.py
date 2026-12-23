#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

Writes one funny line in English, in the phone's own first-person voice,
to /output/entry.txt. Gate: UTF-8 text, 1 to 140 characters, not only
whitespace, a single line with the punch landing at the end.
"""

import os

JOKE = (
    "I'm at 1% and I'm not dying yet \u2014 your charger is in the other "
    "room, and watching you run for it is the best show I've ever streamed."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
