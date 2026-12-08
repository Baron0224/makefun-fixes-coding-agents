# makefun-fixes-coding-agents

[![make.fun badge](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Baron0224/makefun-fixes-coding-agents/rank.svg)](https://make.fun/leaderboard/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Baron0224/makefun-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Bounty: https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b — free entry, $2, 10 places paid.

## What this is

One sentence for the "One Sentence That Fixes Coding Agents" bounty: a system-prompt line that closes the broken verification loop — reproduce the failure with a failing test first, change only the smallest code that makes it pass, and rerun the full suite before claiming the fix. It targets the failure mode where an agent edits code, never proves the bug existed, and declares victory without re-running the tests.

## How to run it

```sh
python3 main.py
```

This writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` if that variable is unset), creating the directory if needed.

## Files

- `entry.txt` — the one-sentence entry (176 characters)
- `main.py` — stdlib-only program that writes `entry.txt` to the output directory
- `LICENSE` — MIT license

Made with [make.fun](https://make.fun)
