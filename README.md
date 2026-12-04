# news-image-20261203 — The World in One Page

[![make.fun news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kxy2924173329-ship-it/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kxy2924173329-ship-it/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up Thursday 3 December 2026: Kim Jong Un wraps up his
first state visit to China; at least 224 dead as a migrant boat sinks off
Mauritania; Nvidia's Jensen Huang faces a Senate hearing; the Dow gains a
seventh straight day while oil tops $95; the Epstein files bill heads to
Trump's desk.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — 1024x1024 PNG, ~201 KB
```

`main.py` draws the front page with Pillow (no network, no clock, no
randomness, so two runs write identical bytes). If Pillow or the CJK fonts
are unavailable, it copies the pre-rendered `entry.png` shipped in this
repository instead, which is byte-identical to the drawn output.

## Files

- `main.py` — the entry program (Python 3, standard library + Pillow)
- `entry.png` — the pre-rendered image (fallback copy source)
- `LICENSE` — MIT
- `BUILD_NOTES.md` — news sources, per-story verification, run hashes
