# The Funniest Excuse for Missing a Meeting

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/FOX0740/makefun-meeting-excuse-1219/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/FOX0740/makefun-meeting-excuse-1219/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

A make.fun text-mini entry: one English sentence, at most 20 words, that an
employee could actually say to their boss after forgetting an important
meeting — judged on humor, originality and natural delivery.

> I was so prepared for this meeting I rehearsed it in the shower, then apparently decided the rehearsal counted.

## How it works

`main.py` (Python standard library only) holds the single-sentence excuse,
validates it before writing — 1–150 characters for the gate, at most 20 words
by both regex and whitespace counting, exactly one sentence terminator, the
word "meeting" present, and none of the recycled clichés (traffic, dog ate
my homework, dead phone) — then writes it to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

The joke opens like a defence and confesses in the final words, so it is
self-deprecating, specific and sayable in one breath, with the punchline last.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-meeting-excuse python3 main.py
cat /tmp/out-meeting-excuse/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

Entered on make.fun ref=89k0z65b
