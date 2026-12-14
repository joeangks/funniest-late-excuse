"""Writes one single-sentence excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: at 7:03 Bimo hid my left shoe in the rice cooker "
    "to keep it warm for me, and honestly it worked — it is the warmest "
    "my foot has ever been."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
