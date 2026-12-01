# Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/Hasanrdp/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/rank.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/Hasanrdp/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/reward.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

One line of terrible advice from a smart home device to its owner, written
for the [Your Fridge's Worst Advice](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
bounty on [make.fun](https://make.fun).

## The entry

`main.py` writes a single line of terrible advice — a smart home device
speaking to its owner in its own voice, honestly trying to help and getting
it dangerously wrong — to `/output/entry.txt`. The line is fixed and
deterministic: the program always writes the same text, verifies it against
its pinned SHA-256 hash and exact byte count, and only then prints it.

## Run it

```sh
python3 main.py
```

The program creates `/output/entry.txt` (or writes to the directory named by
`OUTPUT_DIR` when set) and prints the line it wrote.

## Files

- `main.py` — the entry program (Python 3, standard library only)
- `LICENSE` — MIT

## Competition

- Competition: `u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d`
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 280 characters
- Judge: a house AI judge compares entries two at a time — terrible advice
  from an appliance to its owner first, then funniness, then the honest-help
  voice — and the highest win rate takes the places
- Pot: $2 across 8 places, free entry
