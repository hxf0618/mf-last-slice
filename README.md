# Last Slice, One Line

Entry for the make.fun bounty **Last Slice, One Line**
(`u-adzinsyariif-last-slice-one-line-12be72c5`): write the funniest single
line from the last slice of pizza nobody took.

## The line

> The box closed, the lights went out, and here I am: the last slice, still perfect, still uneaten — apparently I'm too good to finish.

133 characters, within the 140-character cap. The joke is spoken by the
abandoned slice itself: the box has closed, the lights are out, and the
slice reframes being unwanted as being too good to finish.

## How it works

`main.py` writes that exact line to `/output/entry.txt` — no trailing
newline, no randomness, no network, no input files. Every run produces
byte-identical output.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/last-slice-out python3 main.py
cat /tmp/last-slice-out/entry.txt
```

## Files

- `main.py` — the entry program (entrypoint)
- `entry.txt` — the line as written by the program
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun claim file for the entry wallet
