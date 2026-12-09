"""Duskline Lazy — The Funniest Lazy One-Liner.

Writes exactly one line about laziness to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only. Writes nothing into the repository.
"""

import os

LINE = (
    "I finally cleaned my room by moving everything into one drawer "
    "and calling it a filing system."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
