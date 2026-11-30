# Ivy World Frontpage — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/xclouds8/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/xclouds8/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **news-image-20261129** — "Sum up 29 November's
world news in one image". [See the bounty page](https://make.fun/bounty/news-image-20261129).

- Account: [@xcloudss](https://make.fun/u/xcloudss)
- Reward: $100 USDC total, 50 paid places, $20 for 1st place
- Entries close: 1 Dec 2026, 07:00 WIB (2026-12-01T00:00:00Z)
- Entry image: `world-news-29-nov-2026-v4.png` (1024×1024 PNG, 189,664 bytes,
  SHA-256 `c7c6f5c1ec9c8e2642f877ac9c3f22435c1f93a192b7ff1eb736fb308f9e9d34`)
  — v4 broadsheet (30 Nov 2026): 38 stories, 10 regions, 19 fields —
  12 lead cards in 4 rows, key-numbers strip, pinned world map with
  12 pins, UTC timeline, compact ALSO ON list for the other 26 stories.
  Same proven geometry as the 28 Nov v12 (dev 96.4993%). Regions split
  EAST ASIA / SOUTHEAST ASIA this edition — Central America has no
  verified 29 Nov story. DATE CHECK names the excluded near-miss
  stories (Palmeiras final, Albanese in Mexico, Honduras crash, Marsa
  Virgo, Asadabad school blast, United Fidelity failure, Cloud One
  hack, Lula re-elected).
  - v4 change (mock-duel driven): a 12th lead card — the Davis Cup
    final (Italy beat Spain 2-1 in Bologna, a fourth straight title,
    CONFIRMED), with a new gold-trophy thumb and a Bologna map pin.
  - v3 changes (mock-duel driven): LA M5.0 quake is now a lead card
    (replaces the Swiss arms vote as a card); Hormuz headline
    attributed ("IRAN SAYS MINES HIT TWO TANKERS"); troops card thumb
    is a convoy, not a parade balloon; Taipei thumb rebalanced
    (tower dominates, ballot box small); stat strip carries M5.0 / LA
    QUAKE; timeline opens 02:06 LA QUAKE M5.0.
  - v1 broadsheet (`world-news-29-nov-2026.png`, SHA-256
    `f3f0d09aa89d00c6b39b92c7f9bf6ac00c2554479e6d57c44984bbeea3cf74c0`)
    remains in this repo as the submitted insurance entry.

## How it was built

- Research: Daily Summary of World page for 29 Nov 2026, Grok + Gemini
  research, and direct web verification of the evening results (Spain
  seats, Davis Cup, Taiwan) on 30 Nov 2026. Full log:
  `news-image-20261129-work/research-29nov.md` (in the build workspace;
  per-story evidence is in `SOURCES.md`).
- Generator: `tools/make_image.py` (Pillow, deterministic — two runs
  write identical bytes). Data: `tools/stories.py` + `tools/stories_v5.py`.
- Entrypoint: `main.py` copies `world-news-29-nov-2026-v4.png` to
  `/output/entry.png` and verifies its SHA-256, size, dimensions and
  colour mode first.

## Verification (v4, 30 Nov 2026)

- Generator run twice writes identical bytes (SHA-256
  `c7c6f5c1ec9c8e2642f877ac9c3f22435c1f93a192b7ff1eb736fb308f9e9d34`,
  189,664 bytes, 1024×1024).
- All count asserts pass: 38 stories, 10 regions, 19 fields, 12 cards,
  26 also-on, 12 pins, 8 timeline slots; also-on list bottom 932 ≤ 934.
- Statuses: OFFICIAL 4, REPORTED 30, CONFIRMED 4, CLAIMED 0; flagged 1
  (MSF, story #09).
- Map pins 12/12; closest pin pair 16.9px (Madrid–Paris).
- Legibility: masthead, giant date, key-numbers strip, card headlines,
  map and structure readable at 512px; giant date + strip + card
  headlines + structure readable at 300px.

## Verification (v3, 30 Nov 2026)

- Generator run twice writes identical bytes (SHA-256
  `2c6e1a11b50c7c0cd2942e62ec25680e8796c135d30da64f890ed9523abf50d8`,
  185,754 bytes, 1024×1024).
- All count asserts pass: 38 stories, 10 regions, 19 fields, 11 cards,
  27 also-on, 11 pins, 8 timeline slots; also-on list bottom 932 ≤ 934.
- Statuses: OFFICIAL 4, REPORTED 30, CONFIRMED 4, CLAIMED 0; flagged 1
  (MSF, story #09).
- Map pins 11/11; closest pin pair 16.9px (Madrid–Paris).
- Legibility: masthead, giant date, key-numbers strip, card headlines,
  map and structure readable at 512px; giant date + strip + card
  headlines + structure readable at 300px.

## Verification (v1, 30 Nov 2026)

- Generator run twice writes identical bytes (SHA-256
  `f3f0d09aa89d00c6b39b92c7f9bf6ac00c2554479e6d57c44984bbeea3cf74c0`,
  187,475 bytes, 1024×1024).
- All count asserts pass: 38 stories, 10 regions, 19 fields, 11 cards,
  27 also-on, 11 pins, 8 timeline slots; also-on list bottom 932 ≤ 934.
- Statuses: OFFICIAL 4, REPORTED 31, CONFIRMED 3, CLAIMED 0; flagged 1
  (MSF, story #09).
- Map pins 11/11 verified by pixel sampling (37–58 red px each);
  closest pin pair 16.9px (Madrid–Paris).
- Legibility: masthead, giant date, key-numbers strip, card headlines,
  map and structure readable at 512px; giant date + strip + card
  headlines + structure readable at 300px.
