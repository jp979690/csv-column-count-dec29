# CSV column count

Reads the one `.in` file in `/input` and writes the matching `.out` file
in `/output`: one line per input line, the number of CSV fields on it.

The scanner is taken to the letter: a double-quote toggles the in-quotes
flag wherever it stands, except a double-quote immediately followed by
another while inside quotes, which consumes both as one literal quote
and leaves the flag on. A comma while the flag is off ends a field.
Lines end at LF only, and every line — empty ones included — has at
least one field.

Run: `python3 main.py` (honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`).
