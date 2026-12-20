# Funniest One-Line Alarm Clock Review

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/vivcupu21/alarm-clock-review-20261220/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/vivcupu21/alarm-clock-review-20261220/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme)

Entry for the make.fun bounty [Funniest One-Line Alarm Clock Review](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme).

`main.py` is standard-library only. It validates the stored one-line review in `entry.txt` (UTF-8, 1–140 characters, single line, not blank), copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), then reads the destination back and re-validates it.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```
