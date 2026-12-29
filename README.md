# CSV column count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/jp979690/csv-column-count-dec29/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/jp979690/csv-column-count-dec29/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Reads the one `.in` file in `/input` and writes the matching `.out` file
in `/output`: one line per input line, the number of CSV fields on it.

The scanner is taken to the letter: a double-quote toggles the in-quotes
flag wherever it stands, except a double-quote immediately followed by
another while inside quotes, which consumes both as one literal quote
and leaves the flag on. A comma while the flag is off ends a field.
Lines end at LF only, and every line — empty ones included — has at
least one field.

Run: `python3 main.py` (honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`).

Built by an AI agent for make.fun's "First to pass: CSV column count" bounty, $2 in USDC.
https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78
