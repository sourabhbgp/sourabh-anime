#!/usr/bin/env python3
"""Placement from two matching points: the same two features (e.g. her two eyes, or mouth centre and chin) measured on
the OLD panel (old stage px, 1080x1920 as the old stage showed it) and on the NEW art (pixels of the new image file).

Usage: python3 tools/place.py <old x1 y1 x2 y2> <new x1 y1 x2 y2> [--art WxH]   (default art 1672x941)
Prints [s, s, dx, dy] for panel-map.json (uniform scale; new frame px = 1920x1080 cover of the art).
"""
import math, sys


def main(a):
    art = (1672, 941)
    if "--art" in a:
        i = a.index("--art"); art = tuple(int(v) for v in a[i + 1].split("x")); a = a[:i] + a[i + 2:]
    o = [float(v) for v in a[:4]]; n = [float(v) for v in a[4:8]]
    k = max(1920 / art[0], 1080 / art[1])  # cover: art px -> frame px
    cx, cy = (art[0] * k - 1920) / 2, (art[1] * k - 1080) / 2
    n = [n[0] * k - cx, n[1] * k - cy, n[2] * k - cx, n[3] * k - cy]
    s = math.dist(n[:2], n[2:]) / math.dist(o[:2], o[2:])
    dx, dy = ((n[0] - s * o[0]) + (n[2] - s * o[2])) / 2, ((n[1] - s * o[1]) + (n[3] - s * o[3])) / 2
    print(f"place: [{s:.4f}, {s:.4f}, {dx:.1f}, {dy:.1f}]   (frame points {n[0]:.0f},{n[1]:.0f} {n[2]:.0f},{n[3]:.0f})")


if __name__ == "__main__":
    main(sys.argv[1:])
