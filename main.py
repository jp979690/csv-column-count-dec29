#!/usr/bin/env python3
"""CSV column count: fields per line by the exact quote-toggle scanner.

A double-quote toggles the in-quotes flag wherever it stands, except a
double-quote immediately followed by another while inside quotes, which
consumes both as one literal quote and leaves the flag on. A comma while
the flag is off ends a field. Lines end at LF only; every line, empty
ones included, has at least one field.
"""
import os


def field_count(line: bytes) -> int:
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        byte = line[i]
        if byte == 34:  # double-quote
            if in_quotes and i + 1 < n and line[i + 1] == 34:
                i += 2  # escaped quote: both consumed, flag stays on
                continue
            in_quotes = not in_quotes
        elif byte == 44 and not in_quotes:  # comma outside quotes
            fields += 1
        i += 1
    return fields


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in sorted(os.listdir(in_dir)) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines = lines[:-1]  # the final LF ends the last line, no line after
    out = "".join("%d\n" % field_count(line) for line in lines)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()

# Revision 2026-12-29: re-ran on all five kit examples, byte-identical.
