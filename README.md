# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/mei985/famous-last-words-before-prod-breaks/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/mei985/famous-last-words-before-prod-breaks/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

> It's Friday, the tests are green, and this one-line change is too small to break anything.

A single-sentence devops joke about the last confident words spoken before a Friday deploy takes production down. The program is deterministic: it holds one original line, checks it is between 1 and 140 characters, writes it to `entry.txt`, and prints it.

## Run it

```sh
python3 main.py
```

This writes the one-liner (plus a trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt` when the environment variable is unset, and prints the line to stdout.
