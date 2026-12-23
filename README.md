# Empty Mug, 3 PM

[![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/kampungamanah/empty-mug-b31/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/kampungamanah/empty-mug-b31/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

One text from an empty desk mug begging its owner for an afternoon refill,
written to `/output/entry.txt` by `main.py` (Python 3, standard library only).

## Winner benchmark

Paid one-liner winners are short contrast aphorisms — a 4-word winner scored
741684, while generic-but-cute lines land in the 350–550k band and lose.
So this entry was built to that bar, not to fill the 160-char cap:

- **Economy:** target ≤75 characters (winner: **72** of 160 allowed).
- **Concrete specifics:** ≥3 required (winner has **5** counted in-program:
  3:07pm, the plant, dust, oat latte, refill #3 — plus "empty since 2:40").
- **Contrast turn:** "The plant got water; I got dust."
- **Voice:** first-person mug texting its owner, dramatic and desk-stuck.
- **Final clause:** ends on the ask itself — "Oat latte #3?"

## How it works

`main.py` drafts 10 candidate mug texts and scores each in-program on
specifics (×3), contrast turn (×5), mug voice (×2), economy (full marks at
55–78 chars), and a final-clause drink ask. The winner is picked
deterministically (highest score, then shortest, then earliest drafted)
and written to `/output/entry.txt`. Re-running always produces the same
72-character line:

> 3:07pm. Empty since 2:40. The plant got water; I got dust. Oat latte #3?

## Run

```sh
python3 main.py   # prints the scored candidates, writes /output/entry.txt
```

## License

MIT
