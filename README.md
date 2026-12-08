# Funniest CAPTCHA One-Liner

make.fun bounty entry — "Funniest CAPTCHA One-Liner"
(`u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15`).

## The line

> Please select all squares containing a human. Let's start with you.

**67 characters** — one line, well under the 200-character limit.

The joke comes from the machine's own voice: a polite CAPTCHA instruction
that turns into an accusation in four words. The human proving they are
not a robot becomes one of the grid squares to select.

Six candidates were written and judged head to head in `CANDIDATES.md`;
this line won on every criterion the judge weighs: it is unmistakably a
CAPTCHA speaking to the human, the twist lands on the first read, the
voice is polite, suspicious and faintly smug, it is tight with no
padding, and the angle is fresh.

## Run it

```sh
python3 main.py
```

This prints the line and writes it to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, for local
testing). Only the Python standard library is used.

## Files

- `main.py` — the entry program.
- `CANDIDATES.md` — the six candidate one-liners and the head-to-head
  judging that picked the winner.
- `LICENSE` — MIT License.
