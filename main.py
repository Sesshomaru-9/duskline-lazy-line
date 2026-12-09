"""Duskline Lazy — The Funniest Lazy One-Liner.

Writes exactly one line about laziness to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only. Writes nothing into the repository.
"""

import os

LINE = (
    "I finally cleaned my room by moving everything into one drawer "
    "and calling it a filing system."
)


def normalize(line: str) -> str:
    """Collapse stray whitespace to single spaces and strip the ends."""
    return " ".join(line.split())


def main() -> None:
    line = normalize(LINE)
    # Validate the entry before writing: exactly one line, max 200 chars,
    # no newline inside, and the output file gets exactly one trailing newline.
    assert len(line) <= 200, f"line too long: {len(line)} chars"
    assert "\n" not in line, "line must not contain a newline"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
