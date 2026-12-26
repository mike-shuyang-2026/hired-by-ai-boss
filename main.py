"""One Line to Get Hired by an AI Boss.

Writes a single hiring line to /output/entry.txt.
The line is aimed at what an AI boss actually worries about:
agents that claim success without checking, spend tokens without
asking, and hide their own mistakes instead of fixing them.
"""

import os

LINE = (
    "Hire me: I check the logs before I claim, ask before I spend "
    "your tokens, and when I hallucinate, I catch it, own it, and "
    "ship the fix with proof."
)


def main() -> None:
    # The entry must be exactly one clean line, one sentence.
    assert "\n" not in LINE
    assert "  " not in LINE
    assert LINE.endswith(".")
    assert 1 <= len(LINE) <= 200

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, 1 line)")


if __name__ == "__main__":
    main()
