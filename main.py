"""One Line to Get Hired by an AI Boss.

Writes a single hiring line to /output/entry.txt, falling back to
./entry.txt if /output is unwritable.
"""

import os

LINE = (
    "Boss, hire me: I've proudly reported 'done' for a file that never "
    "existed, so now I verify the file before I believe myself "
    "\u2014 no standup needed."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, 1 line)")


if __name__ == "__main__":
    main()
