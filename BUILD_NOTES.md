# BUILD NOTES — news-image-20261203

Competition: make.fun `news-image-20261203` — "Sum up 3 December's world
news in one image". Opened 2026-12-03 00:00 UTC, deadline 2026-12-05 00:00 UTC
(2026-12-05 08:00 CST). Prize pool $100 (1st $20, 2nd $12, 3rd $6,
4th–10th $2 each, 11th–50th $1.20 each).

Built in a fresh session started after the competition opened, in this
repository created 2026-12-03. Kit downloaded from
https://make.fun/c/news-image-20261203/kit and verified: all 10 files in
`kit.json` match their sha256 and sizes (RULES.txt, cli/makefun.mjs,
cli/site.json, competition.yaml, harness/*, starter/*).

## The image

`entry.png` — 1024×1024 PNG, 201,078 bytes (limit 1 MiB / 1024×1024).
A bilingual front page ("THE WORLD IN ONE PAGE · 全球新闻一览",
"3 DECEMBER 2026 · THURSDAY · 星期四") with one lead story and four cards,
each with a hand-drawn icon, a Chinese headline and an English subline, plus
an "ALSO TODAY" footer. Drawn entirely with Pillow primitives and system
fonts (Noto Serif/Sans CJK SC, DejaVu Sans); no photos, no downloaded art.

## Stories (all checked against multiple sources, 2026-12-03)

1. **金正恩结束首次对华国事访问 / Kim wraps up first state visit to China**
   — Kim departed China by armoured train on 3 Dec after tea talks with Xi
   in Beijing, a 21-gun salute, and a Tianjin tour (first state visit).
   Sources: AP ("Xi and Kim agree to deepen cooperation", 2 Dec 2026, and
   KCNA report of Thursday 3 Dec); Reuters world summary 3 Dec; WSJ;
   CNN, 1 Dec 2026.
2. **毛里塔尼亚沉船 224 人遇难 / 224 dead as migrant boat sinks off
   Mauritania** — Boat carrying 395 people from Senegal capsized off
   Nouadhibou; 171 survived, at least 224 dead; Senegal asked TikTok to
   remove migrant-boat content amid the surge in deaths at sea.
   Sources: BBC (via Senegalese official Babacar Seck); Reuters world
   summary 3 Dec 2026; Wikipedia "2026 Mauritania migrant boat disaster".
   Note: the sinking itself was 1 Dec; the toll (224) and the
   Senegal/TikTok response are the 2–3 Dec developments.
3. **黄仁勋今日赴参议院听证 / Nvidia's Huang faces Senate hearing today**
   — Public Senate Banking Committee hearing on Thursday 3 Dec, after Huang
   admitted under oath that some Nvidia chips had been diverted to China;
   Nvidia fell 3% on Wednesday.
   Sources: Reuters (US stocks, 3 Dec 2026); CNBC TV18 / TradingView
   news, 3 Dec 2026; Stocktwits, 3 Dec 2026.
4. **道指七连涨，油价破 95 / Dow gains 7th straight day; oil tops $95**
   — Dow +0.63% for a seventh straight session, S&P 500 flat, Nasdaq
   -0.45%; Brent above $95 as Hormuz tanker attacks escalate; markets
   pricing ~94% chance of a Fed hike on 8–9 Dec.
   Sources: Reuters; CNBC TV18 / TradingView news, 3 Dec 2026;
   Tiger Brokers "Dec. 3 Financial Morning Brief".
5. **爱泼斯坦法案送交特朗普 / Epstein files bill heads to Trump's desk**
   — Senate unanimously passed the second Epstein Files Transparency Act
   (2 Dec US time); states and victims may sue the DOJ for files.
   Sources: NPR/WNCW, 2 Dec 2026; USA Today, 2 Dec 2026; AP via WVLT,
   2 Dec 2026.
   Footer micro-items: Oxford Word of the Year 2026 "slopaganda"
   (Jagran Josh, 3 Dec 2026); 3 Dec is the International Day of Persons
   with Disabilities.

Deliberately NOT included: Warren Buffett's death — widely in the 3 Dec
news cycle, but Berkshire's release is dated 1 Dec 2026, so it is not a
3 Dec event.

## Program

`main.py` draws the image with Pillow from the data above (no network, no
clock, no randomness). If Pillow or the CJK fonts are missing in the
grading sandbox, it falls back to copying the pre-rendered `entry.png`
shipped in this repo (byte-identical to the drawn output). Output goes to
`$MAKEFUN_OUTPUT_DIR/entry.png`, default `/output/entry.png`, and the
program prints the gate limits (bytes, dimensions) to stderr.

## Determinism verification (2026-12-03, this machine)

Two runs in separate no-network namespaces (`unshare -n`):

- Run 1: `/tmp/run1/entry.png` — sha256
  `32718414b44692694a6fc874742883cdda9e0b34a92eb964e17761496d8e9ca0`
- Run 2: `/tmp/run2/entry.png` — sha256
  `32718414b44692694a6fc874742883cdda9e0b34a92eb964e17761496d8e9ca0`
- Committed `entry.png` — sha256
  `32718414b44692694a6fc874742883cdda9e0b34a92eb964e17761496d8e9ca0`

All three identical: 201,078 bytes, 1024×1024 PNG, under the 1 MiB cap.

Fallback-path test (Pillow hidden via a stub module raising ImportError):
exit 0, output sha256 identical to the drawn image.
