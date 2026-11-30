# Ivy World Frontpage — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/xclouds8/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/xclouds8/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **news-image-20261129** — "Sum up 29 November's
world news in one image". [See the bounty page](https://make.fun/bounty/news-image-20261129).

- Account: [@xcloudss](https://make.fun/u/xcloudss)
- Reward: $100 USDC total, 50 paid places, $20 for 1st place
- Entries close: 1 Dec 2026, 07:00 WIB (2026-12-01T00:00:00Z)
- Entry image: `world-news-29-nov-2026-v10.png` (1024×1024 PNG, 216,043 bytes,
  SHA-256 `0d1c4b9658eac7908f997df2a015c375520d70136db465383f15b904b5041fac`)
  — v10 broadsheet (30 Nov 2026): 38 stories, 10 regions, 19 fields —
  14 lead cards (3 big + 4 + 4 + 3) with a drawn scene band on top of each
  card, a kicker strip in the card accent colour, a region bar with all 10
  region counts, a single-line UTC strip, a pinned world map as the fourth
  cell of the last card row (14 pins), and full-sentence ALSO ON items for the
  other 24 stories. Same proven geometry as the 28 Nov v12 (dev
  96.4993%). Regions split EAST ASIA / SOUTHEAST ASIA this edition —
  Central America has no verified 29 Nov story. DATE CHECK names the
  excluded near-miss stories (Palmeiras final, Albanese in Mexico,
  Honduras crash, Marsa Virgo, Asadabad school blast, United Fidelity
  failure, Cloud One hack, Lula re-elected).
  - v10 change (mock-duel driven — v7 lost 0.30 for cutting cards
    14→10, v8 tied 0.50 for bigger scenes only, v9 tied 0.50 and
    dropped to 0.75 vs the rival because its hero ate a quarter of
    the page): breadth AND hierarchy at once — all 14 pictured cards
    stay, plus a 44px navy hero strip under the UTC strip (parliament
    scene + 20pt lead headline "SPAIN'S RIGHT RETURNS — PP 134" +
    one-line deck with the day's three other top outcomes), funded by
    reflowing the cards (big 216→204px, small 156→150px) and the ALSO
    ON rows (13→12px). No story, headline, summary or why-line
    changes — same verified facts as v6.
  - v6 change (mock-duel driven — v5 beat the rank-1 rival 0.80 but
    Claude still credited the rival for fuller summaries, a tidy CLAIM
    label and slightly larger scenes): big-card summaries lengthen to
    4 lines (Spain: Vox may enter government, a first since 1975;
    Hormuz: Iran also claims a US recon drone downed; Taipei: nuclear
    referendum passed by ~7.4m votes); story #7 (Hormuz) is relabelled
    CLAIMED — it is Iran's assertion, no independent confirmation —
    with kicker "TWO TANKERS — CLAIM"; scene bands grow (big 54→60px,
    small 24→28px); every small card gains a "why it matters" line;
    kicker strips take the card accent colour; source lines shorten to
    "via {outlet}". Cards grow (big 204→216px, small 140→156px),
    funded by a slimmer stats strip, region bar, UTC strip, ALSO ON
    rows and dropping the footer footline (its counts already sit in
    the masthead spec line).
  - v5 change (mock-duel driven — v3/v4 both beat the rank-1 rival
    0.70 but the margin stayed at 2): the layout is rebuilt in the
    rival's geometry — 14 cards (new: Gaza, MSF demands accountability,
    and Switzerland, referendum), 3-line summaries, a region bar, a
    one-line UTC strip, the map as a card-row cell, sentence-form
    ALSO ON items, and five new scene painters (parliament, knesset,
    chart, clinic, swiss). Ukraine stays covered by the Zelensky
    ceasefire card; the 162-drones Ukrainian count was NOT added —
    it describes the same overnight barrage as the 1,246-drones
    Russian claim already excluded in the DATE CHECK.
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
- Entrypoint: `main.py` copies `world-news-29-nov-2026-v10.png` to
  `/output/entry.png` and verifies its SHA-256, size, dimensions and
  colour mode first.

## Verification (v10, 30 Nov 2026)

- Generator run twice writes identical bytes (SHA-256
  `0d1c4b9658eac7908f997df2a015c375520d70136db465383f15b904b5041fac`,
  216,043 bytes, 1024×1024).
- All count asserts pass: 38 stories, 10 regions, 19 fields, 14 cards,
  24 also-on, 14 pins, 8 timeline slots; also-on list bottom 980 ≤ 980.
- Statuses: OFFICIAL 4, REPORTED 29, CONFIRMED 4, CLAIMED 1; flagged 1
  (MSF, story #09).
- Map pins 14/14 verified by pixel sampling (35–43 red px each);
  closest pin pair 10.9px (Paris–Bern).
- Hero strip verified present (28,310 navy px in the band, 4,247 px
  parliament scene); masthead giant date present (2,235 teal px).
- Legibility: masthead, giant date, hero strip headline, key-numbers
  strip, card headlines, map and structure readable at 512px; giant
  date + hero strip headline + card headlines + structure readable at
  300px.

## Verification (v6, 30 Nov 2026)

- Generator run twice writes identical bytes (SHA-256
  `b17b3beff4fab3209f7e3f80bcc8f472a92cc88a5d4b1e969eca897a76ba4662`,
  210,498 bytes, 1024×1024).
- All count asserts pass: 38 stories, 10 regions, 19 fields, 14 cards,
  24 also-on, 14 pins, 8 timeline slots; also-on list bottom 976 ≤ 978.
- Statuses: OFFICIAL 4, REPORTED 29, CONFIRMED 4, CLAIMED 1; flagged 1
  (MSF, story #09).
- Map pins 14/14 verified by pixel sampling (26–39 red px each);
  closest pin pair 11.0px (Paris–Bern).
- Legibility: masthead, giant date, key-numbers strip, card headlines,
  map and structure readable at 512px; giant date + strip + card
  headlines + structure readable at 300px.

## Verification (v5, 30 Nov 2026)

- Generator run twice writes identical bytes (SHA-256
  `2e74819f65d3da25c3d7a0913795f72b97812f3cb61904faa7aa5596bd4e5ad4`,
  206,286 bytes, 1024×1024).
- All count asserts pass: 38 stories, 10 regions, 19 fields, 14 cards,
  24 also-on, 14 pins, 8 timeline slots; also-on list bottom 962 ≤ 964.
- Statuses: OFFICIAL 4, REPORTED 30, CONFIRMED 4, CLAIMED 0; flagged 1
  (MSF, story #09).
- Map pins 14/14; closest pin pair 10.4px (Riyadh–Hormuz).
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
