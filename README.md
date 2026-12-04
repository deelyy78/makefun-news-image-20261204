# The World Today — Friday, 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/deelyy78/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/deelyy78/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up the world's news of
Friday 4 December 2026, for the make.fun competition
`news-image-20261204`.

Lead story: Nvidia chief Jensen Huang is grilled for more than three
hours by the US Senate Banking Committee over an affair with an
executive suspected of Chinese intelligence ties and how US AI chips
reached China despite export controls. Also inside: a Russian strike
on a Kyiv shopping mall kills four, oil slides as attacks on Hormuz
tankers go on, Trump signs 63 pardons and commutations, Sara Duterte
takes the stand at her impeachment trial, Sydney swelters in its
first summer heatwave, and India passes bills to redraw parliament —
plus world briefs.

## How it is built

`draw.py` draws `entry.png` (1024×1024) with PIL at build time; `main.py`
(Python standard library only, no repository imports) copies that image
to `$MAKEFUN_OUTPUT_DIR/entry.png`, so both grader runs are
byte-identical.

## Sources

Reuters, AP, BBC, USA Today — all stories first reported
3–4 December 2026.
