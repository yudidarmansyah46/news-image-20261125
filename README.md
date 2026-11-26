# THE WORLD TODAY — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/c/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/yudidarmansyah46/news-image-20261125/rank.svg)](https://make.fun/c/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/yudidarmansyah46/news-image-20261125/reward.svg)](https://make.fun/c/news-image-20261125)

One image summing up Wednesday 25 November 2026's world news, drawn as a
newspaper front page. Lead story: two oil tankers hit naval mines in the
Strait of Hormuz and catch fire. Also inside: the Houthi strike on Saudi
Arabia's Ras Tanura refinery, the killing of a Hamas security chief in
Gaza, Russian strikes on Odesa and Kyiv, RSF drone strikes in Sudan,
China launching Pakistan's first astronaut, and Huawei's US conviction.

## How it works

- `draw.py` draws the front page with Pillow into `entry.png`
  (1024 × 1024, under 1 MiB).
- `main.py` is standard library only: it copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`), so both
  grader runs write identical bytes.

Run it locally:

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Entry for the [news-image-20261125 competition](https://make.fun/c/news-image-20261125)
on make.fun, by @amber-stork-93.
