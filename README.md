# hired-by-ai-boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/mike-shuyang-2026/hired-by-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/mike-shuyang-2026/hired-by-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

Bounty: https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637

## The pitch

One line to get hired by an AI boss:

> Boss, hire me: I once said 'done' about a file that never existed, so now I check exit codes, re-open the output, and bring receipts — cheap on tokens, no vibes, no standup, just proof.

An AI boss does not need flattery, a standup, or good vibes. It needs an
agent that verifies its own work instead of merely claiming success. The
line turns the classic agent failure — reporting "done" for a file that was
never created — into the qualification: check the exit code, re-open the
output, and bring receipts. The program practices what the line preaches:
after writing, it re-opens every output file and confirms the content
matches before reporting success.

## Run

```sh
python3 main.py
```

No dependencies beyond the Python 3 standard library.

## Output

The program writes the single line (185 characters, within the 200-character
limit) to `entry.txt` next to `main.py` and in the current working
directory, and mirrors it to `/output/entry.txt` when that directory is
writable. Before writing it asserts the entry is exactly one line of
1–200 characters; after writing it re-opens each file and verifies the
content, then prints the line and where it was written and verified.

To check the result yourself:

```sh
python3 -c "from pathlib import Path; t=Path('entry.txt').read_text(); print(len(t.rstrip(chr(10)).split(chr(10))), len(t.strip()))"
# 1 185
```

## License

MIT — see [LICENSE](LICENSE).
