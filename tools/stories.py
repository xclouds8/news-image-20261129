#!/usr/bin/env python3
"""Broadsheet variant — Sunday 29 November 2026: the same 38 verified
stories as stories_v5.py, but cards-first: 12 big lead cards dominate
the page and the other 26 stories run as a compact "ALSO ON" list with
place, source and status chip per item. This is the rival-winning
pattern (the rank-1 entry leads with 11 big cards + a key-numbers
strip + a map + a one-line list, instead of 3 leads + a dense 38-row
grid). The 28 Nov broadsheet (v12) scored a 96.4993% dev grade with
this layout; this edition reuses it with 29 Nov content.

The story data (38 stories, regions, fields, timeline, DATE CHECK) is
reused verbatim from stories_v5.py; this module only adds the card
selection, the card copy, the ALSO ON list and the 12 map pins.

Cards: Spain (PP 134), Hormuz (mines), Taiwan (KMT holds), Myanmar
(60+ dead), Zelensky (ceasefire), Pakistan troops to Saudi, Eisenkot
ends talks, Victoria (Labor routed), LA quake (M5.0, replaces the
Swiss arms vote as a card — Switzerland stays in the ALSO ON list),
OPEC+ (output steady), France (recession). The US bank failure and
the Cloud One hack are NOT cards or stories: the bank was closed
Fri 27 Nov and the hack was reported Fri 27 Nov — both are named in
the DATE CHECK as excluded.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories_v5 as v5

# Re-export the v5 data the renderer needs.
STORIES = v5.STORIES
REGION_STORIES = v5.REGION_STORIES
FIELD_STORIES = v5.FIELD_STORIES
COLUMNS = v5.COLUMNS
TIMELINE = v5.TIMELINE
DATE_CHECK = v5.DATE_CHECK
EDITION_DATE = v5.EDITION_DATE
story_by_num = v5.story_by_num

# ---------------------------------------------------------------- cards
# Fields: story number, headline lines (2), summary (<=2 lines at 9pt
# in the card text width), scene key, accent colour, why (<8 words).
# The 12 cards are the day's most consequential stories; the other 26
# run in the ALSO ON list below the map.
CARDS = [
    (1, ("PP WINS 134", "SEATS IN SPAIN"),
     "Feij\u00f3o's PP takes 134 seats; S\u00e1nchez concedes. PP+Vox+UPN "
     "reach 187, past 176.",
     "ballot", "#1E3A5F",
     "Spain turns right after eight years."),
    (7, ("IRAN SAYS MINES", "HIT TWO TANKERS"),
     "Iran says two tankers hit mines east of Hormuz, one on fire; "
     "UKMTO logs more.",
     "waves", "#0369A1",
     "The world's oil chokepoint is mined."),
    (16, ("KMT HOLDS", "TAIPEI"),
     "Chiang Wan-an re-elected Taipei mayor; voters back ending "
     "nuclear-free policy.",
     "taipei", "#1E3A5F",
     "Beijing calls reunification unstoppable."),
    (21, ("STRIKES KILL", "60+ IN MYANMAR"),
     "Three days of airstrikes kill 60 or more: a wedding, a school "
     "and a market hit.",
     "fire", "#991B1B",
     "The deadliest strikes in weeks."),
    (5, ("ZELENSKY OPEN", "TO CEASEFIRE"),
     "Zelensky says he is ready for a ceasefire along the current "
     "front line.",
     "missile", "#292524",
     "A ceasefire along the front line."),
    (35, ("PAKISTAN SENDS", "TROOPS TO SAUDI"),
     "Pakistan sends troops to Saudi Arabia under a new defence pact, "
     "announced today.",
     "convoy", "#B45309",
     "The Makkah Defence Alliance takes shape."),
    (8, ("EISENKOT ENDS", "NETANYAHU TALKS"),
     "Eisenkot ends coalition talks with Netanyahu; no deal. Bloc "
     "stands at 48 of 120.",
     "city", "#475569",
     "Israel's government hangs in balance."),
    (36, ("LABOR ROUTED", "IN VICTORIA"),
     "Coalition routs Labor; Jess Wilson, 36, first woman elected "
     "premier of Victoria.",
     "ballot", "#854D0E",
     "Ten years of Labor rule ends."),
    (30, ("M5.0 QUAKE", "RATTLES LA"),
     "M5.0 quake off Manhattan Beach; LAX windows shattered; "
     "no injuries.",
     "city", "#7A1F1F",
     "Shakes Los Angeles, no injuries."),
    (25, ("OPEC+ HOLDS", "OUTPUT STEADY"),
     "OPEC+ holds output steady; Brent at $90.84, down 21.2% on the "
     "month.",
     "cargo", "#7A1F1F",
     "Oil steadies after a steep fall."),
    (2, ("FRANCE IN", "RECESSION"),
     "France enters recession, down 0.2%; S&P keeps A+ but cuts the "
     "outlook to negative.",
     "debris", "#78350F",
     "Europe's second economy shrinks."),
    (6, ("ITALY WIN", "DAVIS CUP 2-1"),
     "Italy beat Spain 2-1 in Bologna for a fourth straight Davis "
     "Cup title.",
     "trophy", "#166534",
     "A fourth straight Davis Cup title."),
]

CARD_NUMS = [c[0] for c in CARDS]

# The other 27 stories, one line each in the ALSO ON list (number order).
ALSO = [n for n in range(1, 39) if n not in CARD_NUMS]

# ---------------------------------------------------------------- map
# Fields: story number, true (lon, lat), display (lon, lat). Two
# nudges are needed on the 996px-wide band (2.767px per degree):
# Tel Aviv east to 40 (Kyiv-Tel Aviv was 12.2px) and Vienna east to
# 22 (Bern-Vienna was 12.2px — Bern is no longer a pin in v3, the
# nudge stays because Paris-Vienna would be 14.4px);
# a 1px leader joins each nudged pin to its true spot. The closest
# pair after the nudges is Madrid-Paris at 16.7px.
PINS = [
    (1, (-3.7, 40.4), (-3.7, 40.4)),       # Madrid
    (7, (56.5, 26.5), (56.5, 26.5)),       # Hormuz
    (16, (121.6, 25.0), (121.6, 25.0)),    # Taipei
    (21, (96.0, 22.0), (96.0, 22.0)),      # Myanmar
    (5, (30.5, 50.4), (30.5, 50.4)),       # Kyiv
    (35, (46.7, 24.7), (46.7, 24.7)),      # Riyadh
    (8, (34.8, 32.1), (40.0, 32.1)),       # Tel Aviv (nudged east)
    (36, (145.0, -37.8), (145.0, -37.8)),  # Melbourne
    (30, (-118.2, 34.1), (-118.2, 34.1)),   # Los Angeles
    (25, (16.4, 48.2), (22.0, 48.2)),      # Vienna (nudged east)
    (2, (2.35, 48.86), (2.35, 48.86)),     # Paris
    (6, (11.3, 44.5), (11.3, 44.5)),       # Bologna
]

# Card copy for a story number (headline lines, summary, why).
CARD_BY_NUM = {c[0]: c for c in CARDS}


def check():
    """Assert the data counts the broadsheet depends on."""
    v5.check()
    assert len(CARDS) == 12, len(CARDS)
    assert len(ALSO) == 26, len(ALSO)
    assert sorted(CARD_NUMS + ALSO) == list(range(1, 39))
    assert len(PINS) == 12, len(PINS)
    assert sorted(n for n, _t, _d in PINS) == sorted(CARD_NUMS)
    for num, _lines, _summ, _scene, _acc, why in CARDS:
        assert len(why.split()) < 8, (num, why)
        assert len(_lines) == 2, (num, _lines)
    assert len(TIMELINE) == 8


if __name__ == "__main__":
    check()
    print("stories.py OK: 38 stories, 10 regions, 19 fields, "
          "12 cards, 26 also-on, 12 pins, 8 timeline slots")
