"""Pixel-canvas drawing module (stdlib only: zlib, struct)."""

import struct
import zlib

INK = (24, 24, 28)
PAPER = (246, 242, 233)
ACCENT = (164, 32, 40)
GREY = (110, 108, 100)
LIGHT = (226, 220, 205)
BLUE = (36, 64, 120)
GOLD = (176, 132, 40)
GREEN = (44, 96, 60)
SKY = (168, 196, 224)


class Canvas:
    def __init__(self, w=1024, h=1024, bg=PAPER):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        if bg is not None:
            r, g, b = bg
            for i in range(0, len(self.px), 3):
                self.px[i] = r
                self.px[i + 1] = g
                self.px[i + 2] = b

    def set_pixel(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i] = color[0]
            self.px[i + 1] = color[1]
            self.px[i + 2] = color[2]

    def rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x1 - x0):
                self.px[base + xx * 3] = color[0]
                self.px[base + xx * 3 + 1] = color[1]
                self.px[base + xx * 3 + 2] = color[2]

    def frame(self, x, y, w, h, color, t=1):
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def line(self, x0, y0, x1, y1, color, t=1):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.rect(x0 - t // 2, y0 - t // 2, t, t, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color, fill=True):
        if fill:
            for dy in range(-r, r + 1):
                span = max(0.0, r * r - dy * dy) ** 0.5
                self.rect(int(round(cx - span)), int(round(cy + dy - 0.5)),
                          int(round(2 * span)) + 1, 1, color)
        else:
            for dy in range(-r, r + 1):
                span = max(0.0, r * r - dy * dy) ** 0.5
                half = max(0.0, span - 0.5)
                x0 = int(round(cx - span))
                x1 = int(round(cx + span))
                mid0 = int(round(cx - half))
                mid1 = int(round(cx + half))
                if half >= 0:
                    if mid0 > x0:
                        self.rect(x0, int(round(cy + dy - 0.5)), mid0 - x0, 1, color)
                    if mid1 < x1:
                        self.rect(mid1 + 1, int(round(cy + dy - 0.5)), x1 - mid1, 1, color)

    def triangle(self, x0, y0, x1, y1, x2, y2, color):
        min_x = max(0, min(x0, x1, x2))
        max_x = min(self.w, max(x0, x1, x2) + 1)
        min_y = max(0, min(y0, y1, y2))
        max_y = min(self.h, max(y0, y1, y2) + 1)

        def cross(ax, ay, bx, by, px, py):
            return (bx - ax) * (py - ay) - (by - ay) * (px - ax)

        for y in range(min_y, max_y):
            for x in range(min_x, max_x):
                c1 = cross(x0, y0, x1, y1, x, y)
                c2 = cross(x1, y1, x2, y2, x, y)
                c3 = cross(x2, y2, x0, y0, x, y)
                if (c1 >= 0 and c2 >= 0 and c3 >= 0) or \
                   (c1 <= 0 and c2 <= 0 and c3 <= 0):
                    self.set_pixel(x, y, color)

    def save_png(self, path):
        raw = bytearray()
        stride = self.w * 3
        for y in range(self.h):
            raw.append(0)
            raw.extend(self.px[y * stride:(y + 1) * stride])
        compressed = zlib.compress(bytes(raw), 6)

        def chunk(tag, data):
            return struct.pack(">I", len(data)) + tag + data + \
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        png = b"\x89PNG\r\n\x1a\n"
        png += chunk(b"IHDR", ihdr)
        png += chunk(b"IDAT", compressed)
        png += chunk(b"IEND", b"")
        with open(path, "wb") as f:
            f.write(png)


def chip(cv, x, y, n):
    import font
    cv.rect(x, y, 26, 16, ACCENT)
    font.draw_text_center(cv, x + 13, y + 1, str(n), 2, PAPER)


def pin(cv, cx, cy, n):
    import font
    cv.circle(cx, cy, 9, ACCENT, fill=True)
    font.draw_text_center(cv, cx, cy - 3, str(n), 1, PAPER)


def band(cv, y, h):
    cv.rect(28, y, 968, h, INK)


if __name__ == "__main__":
    cv = Canvas()
    cv.circle(512, 512, 300, ACCENT, fill=True)
    cv.frame(28, 28, 968, 968, INK, t=4)
    band(cv, 900, 60)
    try:
        chip(cv, 50, 50, "1")
    except ImportError:
        pass
    cv.save_png("/tmp/s2_smoke.png")
    print("wrote /tmp/s2_smoke.png")
