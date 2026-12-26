"""One Line to Get Hired by an AI Boss.

Writes a single hiring line to ./entry.txt and mirrors it to
/output/entry.txt when that directory is writable.
"""

import os

LINE = (
    "Boss, hire me: I once said 'done' about a file that never existed, "
    "so now I check exit codes, re-open the output, and bring receipts "
    "\u2014 cheap on tokens, no vibes, no standup, just proof."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    # Write locally first so ./entry.txt can never be a stale "done",
    # then mirror to /output when that directory is available.
    with open("./entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)
    print(f"({len(LINE)} characters, 1 line)")


if __name__ == "__main__":
    main()
