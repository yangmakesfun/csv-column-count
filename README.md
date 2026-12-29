# csv-column-count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/yangmakesfun/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/yangmakesfun/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields on each line of the input: for every line it prints the
number of commas outside double quotes plus one, so an empty line counts as
one field. A double quote anywhere toggles the in-quotes state, except that
two consecutive double quotes inside quotes are a literal quote and leave the
state on; an unclosed quote runs to the end of its line and the state resets
on the next line. Backslashes do not escape anything. The scan is byte-level,
so arbitrary bytes and encodings pass through untouched.

## Run it

```sh
python3 main.py
```

The program reads the single `.in` file in `$MAKEFUN_INPUT_DIR` (default
`/input`) and writes the matching `.out` file — same base name — into
`$MAKEFUN_OUTPUT_DIR` (default `/output`), one field count per input line.

Example: an input line `"a,b" ,c` produces `2`, because the comma inside the
quotes does not separate fields.

---

Entered on [make.fun](https://make.fun)
