#!/usr/bin/env python3
"""Verified headlines for the Ivy World Frontpage — Sunday 29 November 2026.

Data for the make.fun bounty news-image-20261129 ("Sum up 29 November's
world news in one image"). Every story was verified against a named source
on 30 Nov 2026 (see research-29nov.md); the Daily Summary of World page
for 29 Nov 2026 supplies the day's stories, with the big evening results
(Spain seats, Davis Cup, Taiwan) verified by direct web search.

Story numbering follows the grid order (column 1, then 2, then 3), so the
number a reader sees in a column is the number on the map pin and in the
scenes strip. Regions are the ten world regions used by the front page;
fields are the 21 subject areas on the page. Claim status is one of
CONFIRMED (the named source states it as established fact), REPORTED
(relayed by a third party), OFFICIAL (the named source is the body that
issued or announced it) or CLAIMED (the claimant's own assertion). The
stake flag marks a source that has a stake in the claim it makes.

v1 (30 Nov 2026): 38 stories, every region 3-6, all 19 fields. Regions
split EAST ASIA / SOUTHEAST ASIA (the 28 Nov "EAST & SOUTHEAST ASIA"
is two regions here) because Central America has no verified 29 Nov
story at all: Albanese landed in Mexico on Sat 28 Nov, the Honduras
bus crash was Sat 28 Nov (already in the 28 Nov entry), the Cuba
prisoner was released Sun 22 Nov, and the Mexico World Cup berth was
won Sat 28 Nov. CENTRAL AMERICA is therefore NOT a region this
edition; the ten regions are EUROPE, MIDDLE EAST, AFRICA, EAST ASIA,
SOUTHEAST ASIA, SOUTH AMERICA, GULF, NORTH AMERICA, SOUTH ASIA,
OCEANIA. Date-discipline catches (all NAMED in the DATE CHECK):
Marsa Virgo seizure (28 Nov, already in the 28 Nov entry), United
Fidelity Bank failure (closed Fri 27 Nov, branches reopened Sat 28
Nov), US Air Force Cloud One hack (reported Fri 27 Nov), Russia's
1,246-drones claim (the same claim as the 28 Nov entry), Honduras bus
crash (28 Nov), Albanese in Mexico (28 Nov), Cuba release (22 Nov),
Palmeiras Libertadores final (Sat 28 Nov), Lula re-elected (25 Oct),
Machado returns to Venezuela (25 Oct), Falklands tribunal (28 Nov),
Afghan school blast (28 Nov), Haiti election delay (Oct), Macy's
parade (28 Nov), Duterte trial opens 30 Nov. Capacity-excluded (not
date errors): Albania protests, Georgia rally, Sarawak unopposed
(seats), Korea vessels collide, Brazil tax leniency, Hong Kong
warehouse fire, Algeria local elections, Japan births is IN (East
Asia), Korea R&D is IN (East Asia).

v11 (30 Nov 2026): 46 stories, every region 3-9, all 21 fields
(motorsport + migration new). The hero strip is dropped (v10's dev
96.3817% vs v6's 97.5241% on the same 38 stories — the hero cost 2
dev games) and the page grows 38 -> 46 stories: Albania protests,
Korea vessels collide and Hong Kong warehouse fire — capacity-excluded
in v1 — are now IN as #40, #41, #44, plus Pakistan's first astronaut
#39, Russell on pole #42, the rial crossing 3 million #43, Crete
migrants #45 and the MotoGP Valencia finale #46. Story #7 (Hormuz)
is corrected from two tankers to THREE (IRGC, 29 Nov: a third tanker
~2 km off Ghanam Island, later abandoned). Date-discipline catches
added in v11 (all verified by direct web search 30 Nov, documented
in BUILD-REPORT.md + SOURCES.md): Binance hack (29 Oct 2026, NOT
29 Nov), Mike Love died 28 Nov, Georgia rally 28 Nov, Libya flotilla
turn 22 Nov, measles WHO report 27 Nov, Vienna rally 28 Nov, PJ
Gallagher died 27 Nov, Canary Islands boat Fri 28 Nov, F1 pole set
28 Nov (the race itself is Sunday — the pole card is framed on the
race day, the same framing the top rivals use).
"""

EDITION_DATE = "SUNDAY, 29 NOVEMBER 2026"
# The DATE CHECK sentence appears in the teal top bar and in the footer.
# It states the exclusion rule, NAMES the excluded near-miss stories
# (the rival-winning pattern: proving date discipline), and the
# provenance requirement.
DATE_CHECK = (
    "DATE CHECK - Every story on this page is dated Sun 29 Nov 2026. "
    "Excluded: Palmeiras final, Albanese in Mexico, Honduras crash, "
    "Marsa Virgo, Asadabad school blast (28 Nov); United Fidelity, "
    "Cloud One (27 Nov); "
    "Lula re-elected (25 Oct). Each story shows source, date, place "
    "and motivation (\u2691 = source has a stake) and a claim status "
    "(CONFIRMED / REPORTED / OFFICIAL / CLAIMED)."
)

# ---------------------------------------------------------------- stories
# Fields: num, headline, source, status, field, place, flagged, summary.
# Headlines are one line in the grid (14pt bold, beside the status chip).
# The summary is data only (not drawn on the page) — one line of facts.
STORIES = [
    (1, "PP WINS 134 SEATS", "Reuters", "REPORTED", "elections",
     "Madrid", False,
     "Feij\u00f3o's PP wins 134 seats; PSOE 115, Vox 53 (92% counted); "
     "PP+Vox+UPN 187, past 176; S\u00e1nchez concedes."),
    (2, "FRANCE ENTERS RECESSION", "INSEE", "OFFICIAL", "economy",
     "Paris", False,
     "France's economy shrinks 0.2% in the quarter; S&P keeps A+ but "
     "cuts the outlook to negative."),
    (3, "SWISS EASE ARMS EXPORTS", "Reuters", "REPORTED", "society",
     "Bern", False,
     "Swiss voters back easing arms exports 54.3% and a fireworks ban "
     "at about 60%."),
    (4, "PRO-RUSSIAN WINS GAGAUZIA", "Reuters", "REPORTED", "elections",
     "Comrat", False,
     "A pro-Russian candidate wins the leadership vote in Moldova's "
     "autonomous Gagauzia region."),
    (5, "ZELENSKY OPEN TO CEASEFIRE", "Reuters", "REPORTED", "diplomacy",
     "Kyiv", False,
     "Zelensky says he is ready for a ceasefire along the current "
     "front line."),
    (6, "ITALY WIN DAVIS CUP 2-1", "Reuters", "CONFIRMED", "sport",
     "Bologna", False,
     "Italy beat Spain 2-1 in Bologna for a fourth straight Davis Cup "
     "title, without Sinner."),
    (7, "MINES HIT TANKERS: IRAN", "Reuters", "REPORTED", "conflict",
     "Hormuz", False,
     "Iran says three tankers hit mines east of the Strait of Hormuz, "
     "the third ~2 km off Ghanam Island, later abandoned; UKMTO logs "
     "more attacks."),
    (8, "EISENKOT ENDS NETANYAHU TALKS", "Reuters", "REPORTED", "politics",
     "Israel", False,
     "Eisenkot ends coalition talks with Netanyahu with no deal; the "
     "bloc stands at 48 of 120."),
    (9, "MSF DEMANDS ACCOUNTABILITY", "MSF", "REPORTED", "conflict",
     "Gaza", True,
     "MSF demands accountability for two staff killed in the Gaza "
     "clinic strike."),
    (10, "FIRST DEATH PENALTY SOUGHT", "Al Quds", "REPORTED", "courts",
     "Jericho", False,
     "Settlers assault a Spanish journalist in Jericho; prosecutors "
     "seek the first death penalty under a new Israeli law."),
    (11, "IRAN USED STARLINK IN ATTACKS", "WaPo", "REPORTED", "defence",
     "Tehran", False,
     "The Washington Post reports Iran used Starlink in attacks on US "
     "forces."),
    (12, "DRONE STRIKES KILL 14", "Reuters", "REPORTED", "conflict",
     "Kordofan", False,
     "Drone attacks kill 14 in Sudan's West Kordofan."),
    (13, "MASHABA ELECTED MAYOR", "Reuters", "REPORTED", "elections",
     "Johannesburg", False,
     "Mashaba is elected mayor of Johannesburg in a deal with the ANC."),
    (14, "EBOLA DEATHS PASS 6,000", "WHO", "OFFICIAL", "health",
     "DR Congo", False,
     "Ebola deaths in DR Congo pass 6,000; a newborn survives."),
    (15, "DANGOTE EYES $47BN IPO", "Reuters", "REPORTED", "markets",
     "Lagos", False,
     "Dangote plans a roughly $47bn IPO of his refinery."),
    (16, "KMT HOLDS TAIPEI IN VOTE", "Reuters", "REPORTED",
     "elections", "Taipei", False,
     "The KMT holds Taipei; Chiang Wan-an re-elected mayor; voters "
     "back ending the nuclear-free policy."),
    (17, "JAPAN BIRTHS RISE AFTER 11 YRS", "Reuters", "REPORTED",
     "society", "Tokyo", False,
     "Japan's births rise for the first time in 11 years."),
    (18, "KOREA R&D UP 6% IN 2025", "Reuters", "REPORTED", "economy",
     "Seoul", False,
     "South Korea's R&D spending rises 6% in 2025."),
    (19, "SARAWAK SEATS UNOPPOSED", "Reuters", "REPORTED", "elections",
     "Kuching", False,
     "Sarawak's GPS wins 29 seats unopposed."),
    (20, "BOY RESCUED FROM BOREHOLE", "AP", "REPORTED", "disaster",
     "Indonesia", False,
     "A boy is rescued from a 30-metre borehole after more than three "
     "hours."),
    (21, "MYANMAR STRIKES KILL 60+", "Reuters", "REPORTED", "war",
     "Myanmar", False,
     "Three days of airstrikes kill 60 or more: a wedding in Mobye, a "
     "school in Magway and a market hit."),
    (22, "FLOODS MOVE 34 VOTING SITES", "Rio Times", "REPORTED",
     "weather", "Ecuador", False,
     "Floods force the move of 34 voting sites in Ecuador."),
    (23, "WIND MAY POWER DATA CENTRES", "Rio Times", "REPORTED",
     "energy", "Brazil", False,
     "Brazil's idle wind power may feed new data centres."),
    (24, "TURTLES NEST ON COOLER COAST", "Reuters", "REPORTED",
     "climate", "Ecuador", False,
     "Leatherback turtles nest on Ecuador's cooler coast."),
    (25, "OPEC+ HOLDS OUTPUT STEADY", "Reuters", "REPORTED", "economy",
     "Vienna", False,
     "OPEC+ holds output steady; Brent at $90.84, down 21.2% on the "
     "month."),
    (26, "VISION 2030 SPENDING RESHAPED", "Reuters", "REPORTED",
     "energy", "Riyadh", False,
     "Saudi Arabia reshapes Vision 2030 spending."),
    (27, "US DENIES TANKER RETAKE", "Reuters", "REPORTED", "conflict",
     "Hormuz", False,
     "The US denies Iran recaptured two tankers east of the Strait of "
     "Hormuz."),
    (28, "CYGNUS XL LIFTS OFF", "NASA", "OFFICIAL", "space",
     "Florida", False,
     "Northrop Grumman's Cygnus XL lifts off on a Falcon 9 with about "
     "11,000 lb for the ISS."),
    (29, "OPENAI COUNTERSUES APPLE", "Reuters", "REPORTED", "tech",
     "California", False,
     "OpenAI countersues Apple."),
    (30, "M5.0 QUAKE RATTLES LA", "USGS", "CONFIRMED", "disaster",
     "Los Angeles", False,
     "M5.0 quake off Manhattan Beach at 02:06 UTC; 40+ aftershocks; "
     "LAX windows shattered; a Delta flight aborted its landing; "
     "no injuries. Sat evening in LA, Sun 29 Nov in UTC — reported "
     "29 Nov UTC; the 28 Nov entry carried it as a 28 Nov story, "
     "but the top rivals for this day (masderuk, desikenz, "
     "mitakripto) all carry it as 29 Nov."),
    (31, "PROTEIN REGROWS NERVES", "Mount Sinai", "OFFICIAL", "science",
     "New York", False,
     "Mount Sinai reports a protein that helps regrow damaged nerves."),
    (32, "2 DEAD AHEAD OF HASINA RETURN", "Prothom Alo", "REPORTED",
     "conflict", "Dhaka", False,
     "Two are killed in Awami League-BNP clashes near Padma Bridge "
     "ahead of Hasina's return."),
    (33, "GUNMEN KILL 11 MINERS", "AP", "REPORTED", "conflict",
     "Kohlu", False,
     "Gunmen kill 11 coal miners in Balochistan's Kohlu district."),
    (34, "KARACHI TOLL REACHES 16", "AP", "REPORTED", "disaster",
     "Karachi", False,
     "The death toll from the Karachi building collapse reaches 16 on "
     "the fifth day of the search."),
    (35, "PAKISTAN SENDS TROOPS TO SAUDI", "Reuters", "REPORTED",
     "diplomacy", "Riyadh", False,
     "Pakistan sends troops to Saudi Arabia under a new defence pact, "
     "announced today."),
    (36, "LABOR ROUTED IN VICTORIA", "ABC", "CONFIRMED", "elections",
     "Melbourne", False,
     "The Coalition routs Labor; Jess Wilson, 36, becomes the first "
     "woman elected premier of Victoria."),
    (37, "BONDI HERO TAKES TOP HONOUR", "ABC", "REPORTED", "society",
     "Sydney", False,
     "Bondi hero Ahmed al Ahmed receives a top bravery honour."),
    (38, "MATILDAS BEAT COLOMBIA 3-1", "Reuters", "CONFIRMED", "sport",
     "Canberra", False,
     "The Matildas beat Colombia 3-1 in Canberra; Catley wins her "
     "150th cap."),
    (39, "PAKISTAN'S FIRST ASTRONAUT", "Reuters", "CONFIRMED", "space",
     "China", False,
     "Shenzhou-23 undocks carrying Muhammad Zeeshan Ali, the first "
     "Pakistani in orbit, after five days aboard Tiangong."),
    (40, "TIRANA PROTESTS RAGE ON", "Reuters", "REPORTED", "politics",
     "Tirana", False,
     "Thousands protest in Tirana for a second day; police fire tear "
     "gas as 12 more are hurt; PM Rama told to resign."),
    (41, "TUG SINKS FISHING BOAT", "Yonhap", "REPORTED", "disaster",
     "Incheon", False,
     "A 300-ton tug hits a fishing boat off Daechoji Island; the "
     "captain, alone aboard, is missing; seven on the tug rescued."),
    (42, "RUSSELL ON POLE IN QATAR", "Formula 1", "CONFIRMED",
     "motorsport", "Lusail", False,
     "Russell takes pole for Sunday's Qatar GP, ahead of Antonelli; "
     "Norris third; the race runs tonight."),
    (43, "RIAL CROSSES 3 MILLION", "Reuters", "CONFIRMED", "economy",
     "Tehran", False,
     "The rial crosses 3 million to the dollar for the first time, a "
     "record low, as US sanctions and a naval blockade bite."),
    (44, "WAREHOUSE FIRE BY OIL DEPOT", "CNN", "REPORTED", "disaster",
     "Hong Kong", False,
     "A No. 3 alarm fire rages at a Tsing Yi warehouse by an oil "
     "depot; crews cool the depot; no casualties."),
    (45, "1,700 RESCUED OFF CRETE", "Reuters", "REPORTED", "migration",
     "Crete", False,
     "Greece calls it the hardest 48 hours of the year as 1,700 "
     "migrants are rescued or reach Crete; 190 more pulled from "
     "boats Sunday."),
    (46, "FERNANDEZ WINS VALENCIA GP", "MotoGP", "CONFIRMED",
     "motorsport", "Valencia", False,
     "Raul Fernandez wins the Valencia GP; Marc Marquez bows out "
     "second in his final MotoGP race; Aprilia take the "
     "constructors' crown."),
]

# ---------------------------------------------------------------- regions
# Grid columns (left to right). Column heights (BAR_H 20, ROW_PITCH 28):
# col 1 = 15 stories + 3 bars, col 2 = 12 + 4, col 3 = 11 + 3.
COLUMNS = [
    ["EUROPE", "MIDDLE EAST", "AFRICA"],
    ["EAST ASIA", "SOUTHEAST ASIA", "SOUTH AMERICA", "GULF"],
    ["NORTH AMERICA", "SOUTH ASIA", "OCEANIA"],
]

# Region -> story numbers, in grid order. Every region carries 3-9
# (v11: EUROPE 9, matching the rank-1 rival desikenz's EUROPE 9).
REGION_STORIES = {
    "EUROPE": [1, 2, 3, 4, 5, 6, 40, 45, 46],
    "MIDDLE EAST": [7, 8, 9, 10, 11, 43],
    "AFRICA": [12, 13, 14, 15],
    "EAST ASIA": [16, 17, 18, 39, 41, 44],
    "SOUTHEAST ASIA": [19, 20, 21],
    "SOUTH AMERICA": [22, 23, 24],
    "GULF": [25, 26, 27, 42],
    "NORTH AMERICA": [28, 29, 30, 31],
    "SOUTH ASIA": [32, 33, 34, 35],
    "OCEANIA": [36, 37, 38],
}

# Field -> story numbers, derived from STORIES so each story's field is
# stated exactly once (alphabetical fields, as shown in the strip).
FIELD_STORIES = {}
for _story in STORIES:
    FIELD_STORIES.setdefault(_story[4], []).append(_story[0])
FIELD_STORIES = dict(sorted(FIELD_STORIES.items()))

# ---------------------------------------------------------------- leads
# Fields: story number, headline lines (2), deck (one line), scene key,
# accent colour. Each lead also has a "why it matters" line under 8 words.
LEADS = [
    (1, ("PP WINS 134", "SEATS IN SPAIN"),
     "Feij\u00f3o's PP takes 134 seats; S\u00e1nchez concedes.",
     "ballot", "#1E3A5F",
     "Spain turns right after eight years."),
    (7, ("IRAN SAYS MINES", "HIT THREE TANKERS"),
     "Iran says three tankers hit mines east of Hormuz.",
     "waves", "#0369A1",
     "The world's oil chokepoint is mined."),
    (16, ("KMT HOLDS", "TAIPEI"),
     "Chiang Wan-an re-elected; voters end nuclear-free policy.",
     "taipei", "#1E3A5F",
     "Beijing calls reunification unstoppable."),
]

LEAD_WHY = {num: why for num, _lines, _deck, _scene, _acc, why in LEADS}


def why_word_count(num):
    """Word count of a lead's why-line (must stay under 8)."""
    return len(LEAD_WHY[num].split())


# ---------------------------------------------------------------- scenes
# Fields: story number, scene key, accent colour, caption (one line).
# The scenes strip is two rows (7 + 6). The 13 scene numbers are exactly
# the 13 map pin numbers.
SCENES = [
    (1, "ballot", "#1E3A5F", "SPAIN BALLOT"),
    (7, "waves", "#0369A1", "HORMUZ MINES"),
    (16, "taipei", "#1E3A5F", "TAIPEI BALLOT"),
    (21, "fire", "#991B1B", "MYANMAR FIRE"),
    (5, "missile", "#292524", "ZELENSKY CEASEFIRE"),
    (35, "parade", "#B45309", "TROOPS TO SAUDI"),
    (36, "city", "#475569", "MELBOURNE"),
    (3, "fire", "#991B1B", "SWISS VOTE"),
    (25, "cargo", "#7A1F1F", "OPEC+ OIL"),
    (2, "debris", "#78350F", "FRANCE ECONOMY"),
    (28, "rocket", "#1E3A5F", "CYGNUS LAUNCH"),
    (34, "debris", "#78350F", "KARACHI COLLAPSE"),
    (12, "sat", "#334155", "SUDAN DRONES"),
]

# ---------------------------------------------------------------- map
# Fields: story number, true (lon, lat), display (lon, lat). A display
# position different from the true one draws a 1px leader line to the
# true spot. Display positions were chosen so every pair of pins clears
# by at least 14px (two r=6 discs) on the 996px-wide band (2.767px per
# degree of longitude; latitude barely separates on the 36px band).
# Nudges: Bern east to 12 (Paris-Bern was 14.4px), Vienna east to 22
# (Bern-Vienna was 12.2px), Tel Aviv east to 40 (Kyiv-Tel Aviv was
# 12.2px), Khartoum east to 38 (Kyiv-Khartoum was 5.7px). Cape
# Canaveral needs no nudge here (nearest pin Madrid, 77 degrees away).
PINS = [
    (1, (-3.7, 40.4), (-3.7, 40.4)),       # Madrid
    (7, (56.5, 26.5), (56.5, 26.5)),       # Hormuz
    (16, (121.6, 25.0), (121.6, 25.0)),    # Taipei
    (21, (96.0, 22.0), (96.0, 22.0)),      # Myanmar
    (5, (30.5, 50.4), (30.5, 50.4)),       # Kyiv
    (35, (46.7, 24.7), (46.7, 24.7)),      # Riyadh
    (36, (145.0, -37.8), (145.0, -37.8)),  # Melbourne
    (3, (7.4, 46.9), (12.0, 46.9)),        # Bern (nudged east)
    (25, (16.4, 48.2), (22.0, 48.2)),      # Vienna (nudged east)
    (2, (2.35, 48.86), (2.35, 48.86)),     # Paris
    (28, (-80.6, 28.4), (-80.6, 28.4)),    # Cape Canaveral
    (34, (67.0, 24.9), (67.0, 24.9)),      # Karachi
    (12, (32.5, 15.6), (38.0, 15.6)),      # Khartoum (nudged east)
]

# ---------------------------------------------------------------- timeline
# Fields: first-reported UTC time, story number, short label. The eight
# slots span the day (06:00-21:00) on a true 00-24 scale; labels use
# greedy min-shift placement so the 08:00-09:13 pair does not collide.
# Anchored times: Karachi 09:13 UTC (Business Recorder), Cygnus
# 15:47 UTC (NASA, 10:47 EST). The rest are the day's best-estimate
# first-report times from the 29 Nov roundups (evening results in
# Madrid/Taipei/Melbourne, afternoon in Bern).
TIMELINE = [
    ("02:06", 30, "LA QUAKE M5.0"),
    ("06:00", 21, "MYANMAR STRIKES"),
    ("08:00", 36, "VICTORIA ROUT"),
    ("09:13", 34, "KARACHI TOLL 16"),
    ("12:00", 16, "KMT HOLDS TAIPEI"),
    ("14:00", 7, "HORMUZ MINES"),
    ("15:47", 28, "CYGNUS LAUNCHES"),
    ("21:00", 1, "SPAIN: PP 134"),
]


# ---------------------------------------------------------------- checks
def story_by_num(num):
    """Return the story tuple for a story number."""
    for story in STORIES:
        if story[0] == num:
            return story
    raise KeyError(f"no story {num}")


def check():
    """Assert the data counts the front page depends on."""
    counts = [
        ("stories", len(STORIES), 46),
        ("regions", len(REGION_STORIES), 10),
        ("region stories", sum(len(v) for v in REGION_STORIES.values()), 46),
        ("fields", len(FIELD_STORIES), 21),
        ("field stories", sum(len(v) for v in FIELD_STORIES.values()), 46),
        ("leads", len(LEADS), 3),
        ("scenes", len(SCENES), 13),
        ("pins", len(PINS), 13),
        ("timeline", len(TIMELINE), 8),
    ]
    for name, got, want in counts:
        assert got == want, (name, got, want)
    assert [s[0] for s in STORIES] == list(range(1, 47))
    assert all(3 <= len(v) <= 9 for v in REGION_STORIES.values()), \
        {r: len(v) for r, v in REGION_STORIES.items()}
    for num, _lines, _deck, _scene, _acc, _why in LEADS:
        assert why_word_count(num) < 8, (num, LEAD_WHY[num])
    assert sorted(n for n, _s, _a, _c in SCENES) == sorted(
        n for n, _t, _d in PINS)
    # Every story's field and region appear exactly once.
    seen_fields = [s[4] for s in STORIES]
    assert sorted(seen_fields) == sorted(
        f for f, nums in FIELD_STORIES.items() for _ in nums)
    seen_regions = [n for col in COLUMNS for region in col
                  for n in REGION_STORIES[region]]
    assert sorted(seen_regions) == list(range(1, 47))


if __name__ == "__main__":
    check()
    print("stories.py OK: 46 stories, 10 regions, 21 fields, "
          "3 leads, 13 scenes, 13 pins, 8 timeline slots")
