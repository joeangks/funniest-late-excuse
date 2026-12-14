"""Writes one single-sentence excuse for being late to /output/entry.txt.

The bounty caps the line at 160 characters; main() asserts the cap and
the single-sentence shape before writing, so a future edit that breaks
either rule fails loudly instead of submitting an invalid entry.
"""

import os

LINE = (
    "Sorry I'm late: at 7:03 Bimo hid my left shoe in the rice cooker "
    "to keep it warm, and honestly it worked — warmest that foot "
    "has ever been, rice-scented too."
)


MAX_CHARS = 160


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
