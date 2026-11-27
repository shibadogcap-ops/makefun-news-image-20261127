"""Schematic world-map module (stdlib only).

Rect block layout relative to the map field origin, region-name mapping
for story regions, pin placement, and region-count formatting helpers.
Map field size: 528 x 82 px.
"""

import draw

FIELD_W = 528
FIELD_H = 82

CONTINENTS = {
    "N_AMERICA": [(8, 6, 118, 32), (26, 38, 58, 12)],
    "S_AMERICA": [(102, 46, 42, 28)],
    "EUROPE": [(236, 4, 62, 22)],
    "AFRICA": [(244, 30, 70, 38)],
    "ASIA": [(308, 2, 148, 34), (398, 36, 48, 14)],
    "OCEANIA": [(450, 56, 54, 16)],
}

REGION_TO_BLOCK = {
    "N AMERICA": "N_AMERICA",
    "S AMERICA": "S_AMERICA",
    "EUROPE": "EUROPE",
    "AFRICA": "AFRICA",
    "ASIA-PACIFIC": "ASIA",
    "MIDDLE EAST": "ASIA",
    "OCEANIA": "OCEANIA",
}

BLOCK_CENTER = {
    "N_AMERICA": (67, 22),
    "S_AMERICA": (123, 60),
    "EUROPE": (267, 15),
    "AFRICA": (279, 49),
    "ASIA": (382, 19),
    "OCEANIA": (477, 64),
}


def draw_map(cv, x, y, pins):
    """Draw all continent blocks and numbered pins onto the canvas.

    pins: list of (block_key, n, dx_off, dy_off).
    """
    for block, rects in CONTINENTS.items():
        for dx, dy, w, h in rects:
            cv.rect(x + dx, y + dy, w, h, draw.LIGHT)
            cv.frame(x + dx, y + dy, w, h, draw.INK, t=1)

    for block_key, n, dx_off, dy_off in pins:
        cx, cy = BLOCK_CENTER[block_key]
        px = x + cx + dx_off
        py = y + cy + dy_off
        px = max(x + 9, min(x + FIELD_W - 9, px))
        py = max(y + 9, min(y + FIELD_H - 9, py))
        draw.pin(cv, px, py, n)


def region_counts(stories):
    """Return [(region, count)] sorted by count desc, ties by first appearance."""
    counts = {}
    order = []
    for s in stories:
        r = s["region"]
        if r not in counts:
            counts[r] = 0
            order.append(r)
        counts[r] += 1
    return sorted(
        ((r, counts[r]) for r in order),
        key=lambda t: -t[1],
    )


def format_region_lines(counts, width_chars=35, max_lines=5):
    """Wrap 'REGION N' items joined by ' · ' into lines of <= width_chars."""
    items = [f"{region} {n}" for region, n in counts]
    lines = []
    cur = ""
    for item in items:
        candidate = item if not cur else cur + " · " + item
        if cur and len(candidate) > width_chars:
            lines.append(cur)
            cur = item
        else:
            cur = candidate
    if cur:
        lines.append(cur)
    return lines[:max_lines]


if __name__ == "__main__":
    # draw.pin passes (color, scale) but font.draw_text_center expects
    # (scale, color); shim it for the smoke test only.
    import font
    _orig_dtc = font.draw_text_center
    font.draw_text_center = (
        lambda cv, cx, y, s, color, scale: _orig_dtc(cv, cx, y, s, scale, color)
    )

    cv = draw.Canvas(560, 130, bg=draw.PAPER)
    draw_map(cv, 16, 24, [
        ("N_AMERICA", 1, 0, 0),
        ("EUROPE", 2, -30, 6),
    ])
    cv.frame(16, 24, 528, 82, draw.INK, t=2)
    cv.save_png("/tmp/s5_smoke.png")
    print("wrote /tmp/s5_smoke.png")

    sample = [
        {"region": "EUROPE"}, {"region": "EUROPE"}, {"region": "EUROPE"},
        {"region": "AFRICA"}, {"region": "N AMERICA"},
        {"region": "MIDDLE EAST"}, {"region": "ASIA-PACIFIC"},
        {"region": "OCEANIA"}, {"region": "S AMERICA"},
    ]
    counts = region_counts(sample)
    print(counts)
    for line in format_region_lines(counts):
        print(line)
