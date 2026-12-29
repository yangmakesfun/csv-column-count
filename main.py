#!/usr/bin/env python3
"""Count CSV fields per line.

For each input line, output the number of fields, defined as the number
of commas outside double quotes plus one. A double quote anywhere toggles
the in-quotes flag, except that two consecutive double quotes while inside
quotes are a literal quote and leave the flag on. An unclosed quote runs
to the end of its line; the flag resets on the next line. Backslashes do
not escape anything.
"""

import os
import re
from pathlib import Path

QUOTE = 0x22  # "
COMMA = 0x2C  # ,
# Only quotes and commas can change the count; let the C regex engine
# skip over everything else instead of visiting every byte in Python.
_SPECIAL = re.compile(rb'[",]')


def count_fields(line: bytes) -> int:
    # Fast path: with no quotes at all, every comma separates fields.
    # bytes.count runs in C and covers most lines of large inputs.
    if QUOTE not in line:
        return line.count(COMMA) + 1
    fields = 1
    in_quotes = False
    n = len(line)
    skip = -1  # position of the second quote of an escaped pair
    for match in _SPECIAL.finditer(line):
        i = match.start()
        if i == skip:
            continue
        if line[i] == QUOTE:
            if in_quotes and i + 1 < n and line[i + 1] == QUOTE:
                skip = i + 1  # escaped literal quote; flag stays on
                continue
            in_quotes = not in_quotes
        elif not in_quotes:
            fields += 1
    return fields


def process(data: bytes) -> bytes:
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        # A single trailing LF terminates the last line rather than
        # starting a new empty one. (split() already preserves any
        # further empty lines before it.)
        lines.pop()
    out = [str(count_fields(line)) for line in lines]
    return ("\n".join(out) + "\n").encode() if out else b""


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inputs = sorted(input_dir.glob("*.in"))
    if len(inputs) != 1:
        raise SystemExit(f"expected exactly one .in file in {input_dir}, found {len(inputs)}")
    source = inputs[0]
    output_dir.mkdir(parents=True, exist_ok=True)
    result = process(source.read_bytes())
    (output_dir / (source.stem + ".out")).write_bytes(result)


if __name__ == "__main__":
    main()
