"""Friend A's mouths on the NEW S3-07a/b/c (2026-11-17 redraw: A beside him, facing camera, glass in hand).

A's drawn mouth is an open smile (upper dark line, a strip of teeth, pink tongue, lower line). The three plates have
the same A (0 px change in the mouth box), so one set of patches serves 07a, 07b and 07c. All four states are made from
A's OWN mouth pixels (no new drawing), per column x of the mouth:
  [top, top + LT)      the upper line (kept as drawn: its ink, its corner tick)
  [top + LT, bot]      the opening + lower line: squeezed into s * (its height) rows (area average); below that, skin
                       (a straight blend of the skin just above and just below the mouth)
  closed  s = 0     only the upper line: a closed smile line
  slight  s = 0.35  a thin dark opening, the lower line close under it
  aa      s = 0.70
  wide    s = 1.0   the plate's own mouth
The lip-shadow tick under the mouth (x 619 to 628, y 870 to 875) is the plate's, untouched in every state.
Writes ../mouthsA/mouth0..3.png (RGBA, box BOX) and ../work/A-mouths-check.png (4 states at 6x).
Run: .venv-parler/bin/python v5-07/make_mouths_A.py
"""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FACES = HERE.parent
FRAMES = FACES.parents[2] / "board" / "frames"
BOX = (590, 830, 80)                     # x, y, size (plate px)
X0, X1 = 606, 654                        # mouth columns
YA, YB = 840, 869                        # rows that may hold the mouth (the lip-shadow tick starts at 870)
SKIN = np.array([253.0, 167.0, 96.0])
LT = 2.6                                 # upper line thickness (px) kept in every state
STATES = [("closed", 0.0), ("slight", 0.35), ("aa", 0.70), ("wide", 1.0)]


def spans(a):
    """per column: (top, bot) of the mouth (rows where the colour leaves the skin), or None."""
    out = {}
    for x in range(X0, X1):
        d = np.abs(a[YA:YB, x] - SKIN).sum(1)
        r = np.flatnonzero(d > 45)
        if x <= 609:                        # the cheek outline at the left, not the mouth
            r = r[r + YA < 866]
        if len(r):
            out[x] = (YA + r[0], YA + r[-1])
    return out


def render(a, s, ss=12):
    out = a.copy()
    sp = spans(a)
    # skin fill per column: the skin 3 rows under the mouth, smoothed across columns (no stripes)
    xs = sorted(sp)
    fill = np.array([a[min(sp[x][1] + 3, YB), x] for x in xs])
    fill = nd.gaussian_filter1d(fill, 3.0, axis=0, mode="nearest")
    fill = dict(zip(xs, fill))
    ink = np.array([62.0, 30.0, 22.0])
    for x, (top, bot) in sp.items():
        H = bot + 1 - top                  # rows in the mouth (incl. the upper line)
        keep = min(LT if s > 0 else 2.1, H)
        rest = H - keep
        h = keep + s * rest                # target height
        above = a[top - 2, x]
        below = a[min(bot + 2, YB), x]
        for y in range(top, bot + 2):
            acc = np.zeros(3)
            for k in range(ss):
                yy = y + (k + 0.5) / ss       # target position (continuous)
                if yy < top + keep:
                    sy = yy
                elif yy < top + h and rest > 0:
                    sy = top + keep + (yy - top - keep) * (rest / max(h - keep, 1e-6))
                else:
                    acc += fill[x]                   # skin (flat cel skin here)
                    continue
                y0 = int(np.floor(sy - 0.5))
                f = sy - 0.5 - y0
                acc += a[y0, x] * (1 - f) + a[y0 + 1, x] * f
            out[y, x] = acc / ss
            if s == 0.0 and y < top + keep + 0.5:          # closed: the kept band is ink (no teeth row under the line)
                v = out[y, x]
                lum = v @ np.array([0.3, 0.59, 0.11])
                w = np.clip((lum - 70) / 60, 0, 1) * (1.0 if y < top + keep - 0.5 else 0.5)
                out[y, x] = v + (ink - v) * w * 0.9
    return out


def render_closed(a, ss=8):
    """closed: skin over the whole mouth, then ONE anti-aliased ink line along A's own upper-lip edge (smoothed across
    columns: no stair steps), 2 px thick, thinning at the right corner; no teeth row under it."""
    out = a.copy()
    sp = spans(a)
    xs = np.array(sorted(sp), np.float64)
    tops = np.array([sp[int(x)][0] for x in xs], np.float64)
    fill = nd.gaussian_filter1d(np.array([a[min(sp[int(x)][1] + 3, YB), int(x)] for x in xs]), 3.0, axis=0,
                                mode="nearest")
    yc = nd.gaussian_filter1d(tops, 2.0, mode="nearest") + 1.0        # the line's centre
    ink = np.array([62.0, 30.0, 22.0])
    x0, x1 = xs[0], xs[-1]
    for k, x in enumerate(xs):
        xi = int(x)
        top, bot = sp[xi]
        thick = 2.1 * np.clip((x1 - x) / 6.0, 0.35, 1.0) * np.clip((x - x0 + 1) / 2.0, 0.6, 1.0)
        for y in range(top - 1, bot + 2):
            cov = 0.0
            for j in range(ss):
                yy = y + (j + 0.5) / ss
                cov += abs(yy - (yc[k] + 0.5)) <= thick / 2
            cov /= ss
            out[y, xi] = fill[k] * (1 - cov * 0.92) + ink * cov * 0.92
    return out


def main():
    a = np.asarray(Image.open(FRAMES / "S3-07a.png").convert("RGB"), np.float32)
    for c in "bc":   # the three plates must share A's mouth
        o = np.asarray(Image.open(FRAMES / f"S3-07{c}.png").convert("RGB"), np.float32)
        d = np.abs(o[YA - 10:YB + 10, X0 - 10:X1 + 10] - a[YA - 10:YB + 10, X0 - 10:X1 + 10]).max()
        assert d < 4, (c, d)
    x, y, S = BOX
    (FACES / "mouthsA").mkdir(exist_ok=True)
    tiles = []
    for i, (name, s) in enumerate(STATES):
        r = render_closed(a) if s == 0.0 else render(a, s)
        ch = np.abs(r - a).max(2) > 0.5
        m = nd.binary_dilation(ch, iterations=2).astype(np.float32)
        m = np.clip(nd.gaussian_filter(m, 0.8) * 1.5, 0, 1)
        m[ch] = 1.0
        patch = np.dstack([r[y:y + S, x:x + S], m[y:y + S, x:x + S] * 255]).clip(0, 255).astype(np.uint8)
        Image.fromarray(patch, "RGBA").save(FACES / "mouthsA" / f"mouth{i}.png")
        comp = a[y:y + S, x:x + S] * (1 - m[y:y + S, x:x + S, None]) + r[y:y + S, x:x + S] * m[y:y + S, x:x + S, None]
        tiles.append(np.asarray(Image.fromarray(comp.clip(0, 255).astype(np.uint8)).resize((S * 6, S * 6), Image.NEAREST)))
    (FACES / "work").mkdir(exist_ok=True)
    Image.fromarray(np.concatenate(tiles, 1)).save(FACES / "work" / "A-mouths-check.png")
    (FACES / "mouthsA" / "box.json").write_text(json.dumps(dict(
        plates=["S3-07a", "S3-07b", "S3-07c"], box=list(BOX), method=__doc__.split("\n")[3].strip(),
        states=[dict(mouth=i, name=n, open=s) for i, (n, s) in enumerate(STATES)]), indent=1))


if __name__ == "__main__":
    main()
