# The World in One Page — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news-05-b548/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news-05-b548/reward.svg)](https://make.fun/bounty/news-image-20261205)

A single 1024×1024 news sheet for Saturday 5 December 2026: 30 numbered
stories, 13 of them pictured, with a KPI strip, a pinned world map, an
ALSO panel (14–30) and a DATE CHECK box. Every story carries its status
label — CONFIRMED, REPORTED, CLAIM or SCHEDULED — exactly as verified in
the two-source wire pool for the day.

## How it is built

- `gen.py` renders `entry.png` with Pillow at build time.
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR/entry.png` for the grader (no Pillow needed there).

## Entry

![entry](entry.png)
