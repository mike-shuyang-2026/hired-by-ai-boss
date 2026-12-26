"""One Line to Get Hired by an AI Boss.

Writes a single hiring line to entry.txt (next to this script and in the
current working directory) and mirrors it to /output/entry.txt when that
directory is writable. Every written file is re-opened and checked, so
"done" always comes with receipts.
"""

from pathlib import Path

LINE = (
    "Boss, hire me: I once said 'done' about a file that never existed, "
    "so now I check exit codes, re-open the output, and bring receipts "
    "\u2014 cheap on tokens, no vibes, no standup, just proof."
)


def _write_and_verify(path: Path) -> bool:
    """Write LINE to path, re-open it, and confirm the content matches."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE + "\n", encoding="utf-8")
        return path.read_text(encoding="utf-8") == LINE + "\n"
    except OSError:
        return False


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

    targets = [
        Path(__file__).resolve().parent / "entry.txt",
        Path.cwd() / "entry.txt",
        Path("/output/entry.txt"),
    ]
    written: list[str] = []
    for target in targets:
        if str(target) in written:
            continue
        if _write_and_verify(target):
            written.append(str(target))

    if not written:
        raise SystemExit("could not write and verify entry.txt anywhere")

    print(LINE)
    print(f"({len(LINE)} characters, 1 line)")
    print("written and verified: " + ", ".join(written))


if __name__ == "__main__":
    main()
