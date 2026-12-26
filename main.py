import os

LINE = (
    "Hire me: I once debugged my own hallucination by checking the logs, "
    "found I was the bug, and shipped the fix before standup."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
