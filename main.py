"""One Line, One Whole Story — entry for HuMingGang/one-line-story.

Writes one line (158 chars) telling a whole tiny story to /output/entry.txt.
Python 3.13, standard library only, no network, no input.
One man, one kept piano key, twenty years, one question at the end.
"""

import os

LINE = (
    "He sold the piano to pay the rent and kept one key; "
    "twenty years later his daughter found it in a drawer, "
    "pressed it, and asked him what song it used to play."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
