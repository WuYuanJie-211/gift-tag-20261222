# The Strangest Gift Tag

[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/WuYuanJie-211/gift-tag-20261222/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/WuYuanJie-211/gift-tag-20261222/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)

A one-line gift tag with an implied history: the geese know something,
and bread is the price of their silence.

## How to run

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt` (creating `/output`
if needed, file mode 0644) and exits with status 0. Python 3 standard
library only; the program never writes into the repository itself.

## Output

A single line, within the 1-120 character gate, followed by one
trailing newline. The script validates the length before writing and
fails instead of emitting an out-of-gate entry.
