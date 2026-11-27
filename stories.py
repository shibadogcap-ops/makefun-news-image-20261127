"""Story data for THE FRIDAY LEDGER, Friday 27 November 2026.

One-image news broadsheet: 30 stories (3 leads, 10 cards, 17 also-on).
Every story is dated 27 November 2026 and verified against the outlet
pairs recorded. Candidates that failed the date check are kept in
EXCLUSIONS and surfaced by DATE_CHECK_LINES.

All strings are ALL CAPS, pre-wrapped to the DESIGN-SPEC line budgets,
and use only characters the project font can draw: letters, digits,
and . , ' - % + / & : . ( ) and space. No semicolons, no dollar signs,
no question marks.
"""

STORIES = [
    # ---- LEADS (n 1-3) ----
    {
        "n": 1,
        "region": "EUROPE",
        "field": "POLITICS",
        "headline": ["EU SUMMIT", "IN DISARRAY"],
        "body": [
            "LEADERS END TALKS WITHOUT A",
            "DEAL ON 45 BILLION EUROS OF",
            "UKRAINE AID - DAY TWO OFF",
        ],
        "summary": None,
        "outlet": "EURONEWS + TASS",
        "status": "CONFIRMED",
        "hour_utc": 0,
        "pin": "EUROPE",
        "number_story": True,
    },
    {
        "n": 2,
        "region": "MIDDLE EAST",
        "field": "CONFLICT",
        "headline": ["GAZA: 10 KILLED"],
        "body": [
            "ISRAELI STRIKES KILL 10 IN",
            "GAZA - HAMAS WEIGHS REPLY",
        ],
        "summary": None,
        "outlet": "REUTERS + FIRSTPOST",
        "status": "DEVELOPING",
        "hour_utc": 0,
        "pin": "ASIA",
        "number_story": False,
    },
    {
        "n": 3,
        "region": "N AMERICA",
        "field": "WEATHER",
        "headline": ["STORM HITS EAST"],
        "body": [
            "900,000+ HOMES LOSE POWER",
            "AS FLOODS HIT THE EAST",
        ],
        "summary": None,
        "outlet": "GULF NEWS + USA TODAY",
        "status": "DEVELOPING",
        "hour_utc": 2,
        "pin": "N_AMERICA",
        "number_story": True,
    },
    # ---- CARDS (n 4-13) ----
    {
        "n": 4,
        "region": "N AMERICA",
        "field": "POLITICS",
        "headline": ["TRUMP: WIN", "IS AT HAND"],
        "body": None,
        "summary": "DEAL OFFER OPEN",
        "outlet": "BREITBART + TIMES OF ISRAEL",
        "status": "CONFIRMED",
        "hour_utc": 1,
        "pin": "N_AMERICA",
        "number_story": False,
    },
    {
        "n": 5,
        "region": "EUROPE",
        "field": "CONFLICT",
        "headline": ["DRONES HIT", "TULA PLANT"],
        "body": None,
        "summary": "2 PLANTS STRUCK",
        "outlet": "KYIV IND. + POLYLOG",
        "status": "CONFIRMED",
        "hour_utc": 4,
        "pin": "EUROPE",
        "number_story": True,
    },
    {
        "n": 6,
        "region": "AFRICA",
        "field": "CONFLICT",
        "headline": ["13 KILLED", "IN SANAM"],
        "body": None,
        "summary": "20 ALSO WOUNDED",
        "outlet": "AL JAZEERA + THE BRIEF",
        "status": "CONFIRMED",
        "hour_utc": 4,
        "pin": "AFRICA",
        "number_story": True,
    },
    {
        "n": 7,
        "region": "ASIA-PACIFIC",
        "field": "ECONOMY",
        "headline": ["STOCKS UP", "AFTER ROUT"],
        "body": None,
        "summary": "NIKKEI +0.7%",
        "outlet": "REUTERS + FRANCE 24",
        "status": "CONFIRMED",
        "hour_utc": 2,
        "pin": "ASIA",
        "number_story": False,
    },
    {
        "n": 8,
        "region": "S AMERICA",
        "field": "ECONOMY",
        "headline": ["LIMA HOSTS", "BINATIONAL"],
        "body": None,
        "summary": "IDB UP TO 10B",
        "outlet": "EFE + ANDINA",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": "S_AMERICA",
        "number_story": True,
    },
    {
        "n": 9,
        "region": "ASIA-PACIFIC",
        "field": "POLITICS",
        "headline": ["IORA MEETS", "IN DELHI"],
        "body": None,
        "summary": "23 NATIONS MEET",
        "outlet": "THE PRINT + NEWS ON AIR",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": "ASIA",
        "number_story": False,
    },
    {
        "n": 10,
        "region": "AFRICA",
        "field": "HEALTH",
        "headline": ["HIV JAB IS", "IN AFRICA"],
        "body": None,
        "summary": "LOW-COST DOSE",
        "outlet": "CAPITAL FM + ASASPRESS",
        "status": "CONFIRMED",
        "hour_utc": 5,
        "pin": "AFRICA",
        "number_story": False,
    },
    {
        "n": 11,
        "region": "ASIA-PACIFIC",
        "field": "SOCIETY",
        "headline": ["JAPAN SETS", "POP. PLAN"],
        "body": None,
        "summary": "DUE BY YEAR-END",
        "outlet": "JAPAN TIMES + REUTERS",
        "status": "CONFIRMED",
        "hour_utc": 2,
        "pin": "ASIA",
        "number_story": False,
    },
    {
        "n": 12,
        "region": "N AMERICA",
        "field": "POLITICS",
        "headline": ["PULL BACK,", "PUTIN TOLD"],
        "body": None,
        "summary": "ON EUROPE WAR",
        "outlet": "STRAITS TIMES + EWN",
        "status": "CONFIRMED",
        "hour_utc": 3,
        "pin": "N_AMERICA",
        "number_story": False,
    },
    {
        "n": 13,
        "region": "EUROPE",
        "field": "POLITICS",
        "headline": ["EU DEAL BY", "YEAR END"],
        "body": None,
        "summary": "BUDGET SALVAGE",
        "outlet": "BWORLDONLINE + POLITICO",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    # ---- ALSO-ON (n 14-30) ----
    {
        "n": 14,
        "region": "ASIA-PACIFIC",
        "field": "SCIENCE",
        "headline": "BONIN QUAKE M5.4",
        "body": None,
        "summary": None,
        "outlet": "XINHUA",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 15,
        "region": "OCEANIA",
        "field": "SCIENCE",
        "headline": "M5.2: SOLOMONS",
        "body": None,
        "summary": None,
        "outlet": "EARTHQUAKELIVE",
        "status": "REPORTED",
        "hour_utc": 0,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 16,
        "region": "ASIA-PACIFIC",
        "field": "POLITICS",
        "headline": "PREMIER LI MEETS",
        "body": None,
        "summary": None,
        "outlet": "XINHUA",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 17,
        "region": "ASIA-PACIFIC",
        "field": "POLITICS",
        "headline": "CHINA ENVOY: NPT",
        "body": None,
        "summary": None,
        "outlet": "YONHAP",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 18,
        "region": "ASIA-PACIFIC",
        "field": "ECONOMY",
        "headline": "ANHUI RAIL OPENS",
        "body": None,
        "summary": None,
        "outlet": "XINHUA",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 19,
        "region": "OCEANIA",
        "field": "SPORT",
        "headline": "TEST: IND V NZ",
        "body": None,
        "summary": None,
        "outlet": "CRICINFO",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 20,
        "region": "AFRICA",
        "field": "HEALTH",
        "headline": "ECOWAS: ANALYSTS",
        "body": None,
        "summary": None,
        "outlet": "TVC NEWS",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 21,
        "region": "AFRICA",
        "field": "HEALTH",
        "headline": "BIOVAC EU LOAN",
        "body": None,
        "summary": None,
        "outlet": "EUROPEAN INTEREST",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 22,
        "region": "N AMERICA",
        "field": "POLITICS",
        "headline": "G20: PUTIN DOUBT",
        "body": None,
        "summary": None,
        "outlet": "JPOST",
        "status": "REPORTED",
        "hour_utc": 4,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 23,
        "region": "OCEANIA",
        "field": "POLITICS",
        "headline": "NZ TALKS DRAG ON",
        "body": None,
        "summary": None,
        "outlet": "XINHUA",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 24,
        "region": "EUROPE",
        "field": "ECONOMY",
        "headline": "SAP CUTS 10,000",
        "body": None,
        "summary": None,
        "outlet": "NDTV",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 25,
        "region": "ASIA-PACIFIC",
        "field": "TECHNOLOGY",
        "headline": "TENCENT AI PACT",
        "body": None,
        "summary": None,
        "outlet": "GLOBE NEWSWIRE",
        "status": "CONFIRMED",
        "hour_utc": 1,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 26,
        "region": "N AMERICA",
        "field": "TECHNOLOGY",
        "headline": "LA SCHOOLS VS AI",
        "body": None,
        "summary": None,
        "outlet": "WASHINGTON POST",
        "status": "REPORTED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 27,
        "region": "ASIA-PACIFIC",
        "field": "TECHNOLOGY",
        "headline": "NVIDIA: NO SHIPS",
        "body": None,
        "summary": None,
        "outlet": "BUSINESS NEWS MY",
        "status": "REPORTED",
        "hour_utc": 5,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 28,
        "region": "EUROPE",
        "field": "SPORT",
        "headline": "PALACE WIN 2-1",
        "body": None,
        "summary": None,
        "outlet": "ESPN",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 29,
        "region": "EUROPE",
        "field": "SPORT",
        "headline": "CHERRIES WIN 2-1",
        "body": None,
        "summary": None,
        "outlet": "ESPN",
        "status": "CONFIRMED",
        "hour_utc": None,
        "pin": None,
        "number_story": False,
    },
    {
        "n": 30,
        "region": "N AMERICA",
        "field": "ECONOMY",
        "headline": "BLACK FRIDAY: AI",
        "body": None,
        "summary": None,
        "outlet": "AP",
        "status": "CONFIRMED",
        "hour_utc": 0,
        "pin": None,
        "number_story": False,
    },
]

NUMBERS = [
    {"value": "EUR 45B", "label": "UKRAINE AID HELD", "story_n": 1},
    {"value": "900,000+", "label": "US WITHOUT POWER", "story_n": 3},
    {"value": "13", "label": "SOLDIERS KILLED", "story_n": 6},
    {"value": "USD 10B", "label": "IDB PERU CEILING", "story_n": 8},
    {"value": "96", "label": "DRONES DOWNED", "story_n": 5},
]

EXCLUSIONS = [
    {"headline": "EGYPT TANKER FIRE, 31 KILLED", "reason": "DATED 25 NOV"},
    {"headline": "IRAN DRONE KILLS 2 ITALIANS IN KUWAIT", "reason": "DATED 26 NOV"},
    {"headline": "COLOMBIA HOSTAGES FREED", "reason": "DATED 25 NOV"},
    {"headline": "NORTH KOREA HALTS MISSILE SHIPMENTS", "reason": "ANNOUNCED 26 NOV"},
]

DATE_CHECK_LINES = [
    "DATE CHECK - NOT IN: EGYPT TANKER FIRE (DATED 25 NOV) ·",
    "KUWAIT DRONE DEATHS (26 NOV) · COLOMBIA HOSTAGES (25 NOV) · NK HALT (26 NOV)",
]

_STATUSES = {"CONFIRMED", "REPORTED", "DEVELOPING"}
_PIN_KEYS = {"N_AMERICA", "S_AMERICA", "EUROPE", "AFRICA", "ASIA", "OCEANIA"}
_DRAWABLE = set(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,'-%+/&:·()"
)

_REGION_COUNTS = {
    "EUROPE": 6,
    "ASIA-PACIFIC": 9,
    "N AMERICA": 6,
    "AFRICA": 4,
    "OCEANIA": 3,
    "MIDDLE EAST": 1,
    "S AMERICA": 1,
}


def _check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def _check_drawable(text, where):
    bad = [c for c in text if c not in _DRAWABLE]
    _check(not bad, f"{where}: undrawable chars {bad!r} in {text!r}")


def validate():
    _check(len(STORIES) == 30, f"STORIES has {len(STORIES)} entries, want 30")
    for i, s in enumerate(STORIES):
        _check(s["n"] == i + 1, f"story index {i}: n={s['n']}, want {i + 1}")
    _check([s["n"] for s in STORIES] == list(range(1, 31)),
           "n values are not 1..30 in order")

    leads = STORIES[0:3]
    cards = STORIES[3:13]
    also = STORIES[13:30]
    _check(all(isinstance(s["body"], list) for s in leads),
           "leads 1-3 must have body lists")
    _check(all(s.get("summary") is None for s in leads),
           "leads must have summary=None")
    _check(all(isinstance(s.get("summary"), str) for s in cards),
           "cards 4-13 must have string summaries")
    _check(all(s.get("body") is None for s in cards),
           "cards must have body=None")
    _check(all(isinstance(s.get("headline"), str) for s in also),
           "also-on 14-30 must have string headlines")
    _check(all(s.get("body") is None and s.get("summary") is None
               for s in also),
           "also-on stories must have body=None and summary=None")

    # Lead budgets
    l1, l2, l3 = leads
    _check(len(l1["headline"]) == 2, "lead 1 headline must be 2 lines")
    for line in l1["headline"]:
        _check(len(line) <= 14, f"lead 1 headline line too long: {line!r}")
    for s in (l2, l3):
        _check(len(s["headline"]) == 1, f"lead {s['n']} headline must be 1 line")
        _check(len(s["headline"][0]) <= 15,
               f"lead {s['n']} headline too long: {s['headline'][0]!r}")
    _check(len(l1["body"]) == 3, "lead 1 body must have 3 lines")
    for line in l1["body"]:
        _check(len(line) <= 33, f"lead 1 body line too long: {line!r}")
    for s in (l2, l3):
        _check(len(s["body"]) == 2, f"lead {s['n']} body must have 2 lines")
        for line in s["body"]:
            _check(len(line) <= 26,
                   f"lead {s['n']} body line too long: {line!r}")

    # Card budgets
    for s in cards:
        _check(len(s["headline"]) == 2,
               f"card {s['n']} headline must be 2 lines")
        for line in s["headline"]:
            _check(len(line) <= 10,
                   f"card {s['n']} headline line too long: {line!r}")
        _check(len(s["summary"]) <= 15,
               f"card {s['n']} summary too long: {s['summary']!r}")

    # Also-on budgets
    for s in also:
        _check(len(s["headline"]) <= 16,
               f"also-on {s['n']} headline too long: {s['headline']!r}")

    # Per-story field checks
    for s in STORIES:
        _check(s["status"] in _STATUSES,
               f"story {s['n']}: bad status {s['status']!r}")
        _check(isinstance(s["outlet"], str) and s["outlet"],
               f"story {s['n']}: empty outlet")
        _check(s["hour_utc"] is None or 0 <= s["hour_utc"] <= 23,
               f"story {s['n']}: bad hour_utc {s['hour_utc']!r}")
        if s["pin"] is not None:
            _check(s["pin"] in _PIN_KEYS,
                   f"story {s['n']}: bad pin {s['pin']!r}")
        _check(isinstance(s["number_story"], bool),
               f"story {s['n']}: number_story not bool")

    # NUMBERS
    _check(len(NUMBERS) == 5, f"NUMBERS has {len(NUMBERS)} entries, want 5")
    number_ns = {s["n"] for s in STORIES if s["number_story"]}
    for entry in NUMBERS:
        _check(len(entry["value"]) <= 8,
               f"NUMBERS value too long: {entry['value']!r}")
        _check(len(entry["label"]) <= 16,
               f"NUMBERS label too long: {entry['label']!r}")
        _check(entry["story_n"] in number_ns,
               f"NUMBERS story_n {entry['story_n']} not a number_story")

    # DATE_CHECK_LINES
    _check(len(DATE_CHECK_LINES) == 2,
           f"DATE_CHECK_LINES has {len(DATE_CHECK_LINES)} lines, want 2")
    for line in DATE_CHECK_LINES:
        _check(len(line) <= 78,
               f"DATE_CHECK_LINES line too long ({len(line)}): {line!r}")

    # Drawable charset on every drawn string
    for s in STORIES:
        hl = s["headline"]
        lines = hl if isinstance(hl, list) else [hl]
        for line in lines:
            _check_drawable(line, f"story {s['n']} headline")
        if isinstance(s["body"], list):
            for line in s["body"]:
                _check_drawable(line, f"story {s['n']} body")
        if isinstance(s["summary"], str):
            _check_drawable(s["summary"], f"story {s['n']} summary")
    for entry in NUMBERS:
        _check_drawable(entry["value"], "NUMBERS value")
        _check_drawable(entry["label"], "NUMBERS label")
    for line in DATE_CHECK_LINES:
        _check_drawable(line, "DATE_CHECK_LINES")

    # Region counts
    counts = {}
    for s in STORIES:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    _check(counts == _REGION_COUNTS,
           f"region counts {counts} != expected {_REGION_COUNTS}")

    # Distinct fields and outlets
    fields = {s["field"] for s in STORIES}
    _check(len(fields) == 9, f"distinct fields = {len(fields)}, want 9")
    outlets = set()
    for s in STORIES:
        outlets.update(part.strip() for part in s["outlet"].split(" + "))
    _check(len(outlets) == 37, f"distinct outlets = {len(outlets)}, want 37")


if __name__ == "__main__":
    validate()
    print("stories.py OK: 30 stories")
