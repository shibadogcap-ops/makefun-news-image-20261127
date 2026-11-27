"""THE FRIDAY LEDGER - Friday 27 November 2026. 1024x1024 broadsheet."""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
if not os.path.isdir(_HERE):
    _bot = os.environ.get("MAKEFUN_BOT_DIR")
    if _bot and _bot not in sys.path:
        sys.path.insert(0, _bot)

import draw
import font
import map
import stories

CX0 = 28
CX1 = 996
COL_W = 968
AXIS_X0 = 64
AXIS_X1 = 960
AXIS_Y = 148
PX_PER_HOUR = 896 / 24


def _story(n):
    for s in stories.STORIES:
        if s["n"] == n:
            return s
    raise KeyError(n)


def _first_outlet(outlet):
    return outlet.split(" + ")[0]


def _draw_masthead(cv):
    font.draw_text_center(cv, 512, 22, "THE FRIDAY LEDGER", 7, draw.INK)
    draw.band(cv, 76, 26)
    regions = {s["region"] for s in stories.STORIES}
    fields = {s["field"] for s in stories.STORIES}
    line = (f"{len(stories.STORIES)} STORIES · {len(regions)} CONTINENTS · "
            f"{len(fields)} FIELDS · EVERY STORY DATED + SOURCED")
    font.draw_text_center(cv, 512, 82, line, 2, draw.PAPER)


def _draw_dateline(cv):
    font.draw_text(cv, CX0, 108, "NO. 27", 2, draw.GREY)
    font.draw_text_center(cv, 512, 108, "FRIDAY, 27 NOVEMBER 2026", 2,
                          draw.INK)
    font.draw_text_right(cv, CX1, 108, "ALL TIMES UTC", 2, draw.GREY)
    cv.rect(CX0, 128, COL_W, 2, draw.INK)


def _draw_timeline(cv):
    cv.line(AXIS_X0, AXIS_Y, AXIS_X1, AXIS_Y, draw.INK, t=1)
    for h in range(0, 25, 2):
        x = int(round(AXIS_X0 + h * PX_PER_HOUR))
        cv.rect(x, AXIS_Y - 2, 1, 4, draw.INK)
    for h in (0, 6, 12, 18, 24):
        x = int(round(AXIS_X0 + h * PX_PER_HOUR))
        font.draw_text_center(cv, x, 158, f"{h:02d}", 2, draw.GREY)

    groups = {}
    for s in stories.STORIES:
        if s["n"] <= 13 and s["hour_utc"] is not None:
            groups.setdefault(s["hour_utc"], []).append(s)
    for hour in sorted(groups):
        x = int(round(AXIS_X0 + hour * PX_PER_HOUR))
        for i, s in enumerate(sorted(groups[hour], key=lambda t: t["n"])):
            off = [0, -10, 10][i % 3]
            cy = AXIS_Y + off
            cv.circle(x, cy, 8, draw.ACCENT, fill=True)
            font.draw_text_center(cv, x, cy - 3, str(s["n"]), 1,
                                  draw.PAPER)


def _draw_lead_a_art(cv):
    px, py, pw, ph = 652, 180, 344, 204
    cv.frame(px, py, pw, ph, draw.INK, t=1)
    sx0, sy0 = px + 1, py + 1
    sx1, sy1 = px + pw - 1, py + ph - 17
    cv.rect(sx0, sy0, sx1 - sx0, sy1 - sy0, draw.SKY)

    cx0, cy0 = 824, 238
    for i in range(12):
        import math
        a = 2 * math.pi * i / 12
        cv.circle(int(round(cx0 + 34 * math.cos(a))),
                  int(round(cy0 + 34 * math.sin(a))), 4, draw.GOLD,
                  fill=True)

    floor = py + ph - 16
    buildings = [
        (sx0, 60, 26), (sx0 + 60, 40, 30), (sx0 + 120, 90, 40),
        (sx0 + 170, 55, 30), (sx0 + 210, 110, 46), (sx0 + 266, 70, 34),
        (sx0 + 310, 45, 30), (sx0 + 250, 20, 18), (sx0 + 330, 95, 20),
    ]
    for bx, bh, bw in buildings:
        cv.rect(bx, floor - bh, bw, bh, draw.INK)

    cap_y = py + ph - 16
    cv.rect(px + 1, cap_y, pw - 2, 15, draw.LIGHT)
    font.draw_text_center(cv, px + pw // 2, cap_y + 1,
                          "BRUSSELS - TALKS END IN ROW", 2, draw.INK)


def _draw_lead_a(cv):
    s = _story(1)
    font.draw_text(cv, CX0, 180,
                   f"{s['region']} / {s['field']}", 2, draw.ACCENT)
    tag = f"{_first_outlet(s['outlet'])} · {s['status']}"
    font.draw_text_right(cv, 636, 180, tag, 2, draw.GREY)

    for i, line in enumerate(s["headline"]):
        font.draw_text(cv, CX0, 196 + i * 57, line, 7, draw.INK)
    cv.rect(CX0, 304, 608, 3, draw.ACCENT)
    for i, line in enumerate(s["body"]):
        font.draw_text(cv, CX0, 310 + i * 26, line, 3, draw.INK)

    _draw_lead_a_art(cv)


def _draw_lead_bc(cv, n, x0):
    s = _story(n)
    draw.chip(cv, x0, 392, n)
    font.draw_text(cv, x0 + 30, 396,
                   f"{s['region']} / {s['field']}", 2, draw.ACCENT)
    font.draw_text_right(cv, x0 + 472, 396,
                         _first_outlet(s["outlet"]), 2, draw.GREY)
    font.draw_text(cv, x0, 412, s["headline"][0], 5, draw.INK)
    for i, line in enumerate(s["body"]):
        font.draw_text(cv, x0, 449 + i * 26, line, 3, draw.INK)


def _draw_leads_bc(cv):
    cv.rect(512, 392, 1, 104, draw.INK)
    _draw_lead_bc(cv, 2, 28)
    _draw_lead_bc(cv, 3, 524)


def _draw_numbers(cv):
    draw.band(cv, 504, 52)
    for i, entry in enumerate(stories.NUMBERS):
        cx = CX0 + i * 193 + 96
        font.draw_text_center(cv, cx, 508, entry["value"], 4,
                              draw.PAPER)
        font.draw_text_center(cv, cx, 540, entry["label"], 2,
                              draw.PAPER)
    for i in range(1, 5):
        cv.rect(CX0 + i * 193, 504, 1, 52, draw.PAPER)


def draw_top(cv):
    _draw_masthead(cv)
    _draw_dateline(cv)
    _draw_timeline(cv)
    _draw_lead_a(cv)
    _draw_leads_bc(cv)
    _draw_numbers(cv)


# BOTTOM HALF APPEND POINT

CARD_W = 186
CARD_H = 80
CARD_XS = [28, 223, 418, 613, 808]
CARD_YS = [564, 652]
ALSO_COL_XS = [28, 268, 508, 748]
ALSO_ROW_Y0 = 910
ALSO_ROW_STEP = 16

PIN_OFFSETS = {
    1: (-16, -3), 5: (14, 3),
    2: (-56, -6), 7: (-20, 6), 9: (16, -6), 11: (52, 6),
    3: (-38, -6), 4: (0, 6), 12: (38, -6),
    6: (-18, -8), 10: (18, 8),
    8: (0, 0),
}


def _card_tag(s):
    if len(s["outlet"]) <= 13:
        return s["outlet"]
    return s["outlet"].split(" + ")[0]


def _draw_card(cv, s, x, y):
    cv.rect(x, y, CARD_W, CARD_H, draw.LIGHT)
    draw.chip(cv, x, y, s["n"])
    font.draw_text_right(cv, x + CARD_W, y + 4, _card_tag(s), 2,
                         draw.GREY)
    for i, line in enumerate(s["headline"]):
        font.draw_text(cv, x, y + 20 + i * 23, line, 3, draw.INK)
    font.draw_text(cv, x, y + 66, s["summary"], 2, draw.INK)


def _draw_cards(cv):
    cards = [s for s in stories.STORIES if 4 <= s["n"] <= 13]
    for i, s in enumerate(cards):
        _draw_card(cv, s, CARD_XS[i % 5], CARD_YS[i // 5])


def _draw_date_check(cv):
    cv.frame(CX0, 740, COL_W, 36, draw.INK, 1)
    for i, line in enumerate(stories.DATE_CHECK_LINES):
        font.draw_text(cv, 40, 744 + i * 16, line, 2, draw.INK)


def _map_pins():
    pins = []
    for s in stories.STORIES:
        if s["n"] <= 13 and s["pin"] is not None:
            dx, dy = PIN_OFFSETS[s["n"]]
            pins.append((s["pin"], s["n"], dx, dy))
    return pins


def _draw_map_band(cv):
    font.draw_text(cv, CX0, 784, "WHERE IT HAPPENED", 2, draw.INK)
    font.draw_text(cv, 572, 784, "BY REGION", 2, draw.INK)
    map.draw_map(cv, 28, 802, _map_pins())
    counts = map.region_counts(stories.STORIES)
    lines = map.format_region_lines(counts, width_chars=35, max_lines=5)
    for i, line in enumerate(lines):
        font.draw_text(cv, 572, 802 + i * 18, line, 2, draw.INK)


def _draw_also_on(cv):
    font.draw_text(cv, CX0, 892, "ALSO ON FRIDAY", 2, draw.INK)
    also = [s for s in stories.STORIES if s["n"] > 13]
    font.draw_text_right(cv, CX1, 892, f"{len(also)} MORE STORIES", 2,
                         draw.GREY)
    for i, s in enumerate(also):
        col, row = divmod(i, 5)
        x = ALSO_COL_XS[col]
        y = ALSO_ROW_Y0 + row * ALSO_ROW_STEP
        num = str(s["n"])
        font.draw_text(cv, x, y, num, 2, draw.ACCENT)
        font.draw_text(cv, x + font.text_width(num, 2) + 6, y,
                       s["headline"], 2, draw.INK)


def _distinct_outlets():
    outlets = set()
    for s in stories.STORIES:
        outlets.update(part.strip() for part in s["outlet"].split(" + "))
    return len(outlets)


def _draw_footer(cv):
    cv.rect(CX0, 992, COL_W, 1, draw.INK)
    colophon = (f"COMPILED FROM {_distinct_outlets()} SOURCES · "
                "ALL DATED 27 NOVEMBER 2026 · THE FRIDAY LEDGER")
    font.draw_text_center(cv, CX0 + COL_W // 2, 994, colophon, 2,
                          draw.GREY)


def draw_bottom(cv):
    _draw_cards(cv)
    _draw_date_check(cv)
    _draw_map_band(cv)
    _draw_also_on(cv)
    _draw_footer(cv)


def main():
    cv = draw.Canvas(1024, 1024)
    cv.frame(10, 10, 1004, 1004, draw.INK, t=3)
    draw_top(cv)
    draw_bottom(cv)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    cv.save_png(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
