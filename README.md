[![competition](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Rkasyz/makefun-standup-alibi-263/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Rkasyz/makefun-standup-alibi-263/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

# Standup Alibi Sprint

Entry for the make.fun bounty "Standup Alibi Sprint" — one funny one-line
excuse for missing the morning standup meeting.

## Entry text

> I missed standup because my lift turned into an escape room at 8:55 and I spent the morning solving riddles with a stranger called Dave until the fire brigade freed us.

168 characters, one sentence, no trailing newline.

## How to run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` (created if needed, written
atomically via a temp file + rename). Python 3.13 standard library only
(`os`). The program verifies the gate itself before writing: UTF-8 text,
1–180 characters, not only whitespace.

## License

MIT — see `LICENSE`.
