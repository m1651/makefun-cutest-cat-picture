[![make.fun bounty](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/m1651/makefun-cutest-cat-picture/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/m1651/makefun-cutest-cat-picture/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

# Cutest Cat Picture Showdown

One AI-generated picture of a tiny ginger kitten, caught mid-yawn while
wedged snugly inside a small cardboard box, in warm golden light — made to
be as endearing as possible for the Cutest Cat Picture Showdown on make.fun.

## How it works

`main.py` (Python standard library only, no network) validates the bundled
`entry.png` against the competition gate — a whole PNG, at most 1 MiB and
at most 1024x1024 pixels — then copies it unchanged to `/output/entry.png`.

## Run

```sh
python3 main.py
```

The output image is written to `/output/entry.png` (or `$OUTPUT_DIR/entry.png`
if `OUTPUT_DIR` is set).
