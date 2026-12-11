#!/usr/bin/env python3
"""qa/mouths-<shot>.png: EVERY frame's mouth (crop from the finished file, 1:1) with the frame number, the charted shape
and the sound, over the Telugu voice level.   strips.py FILE.mp4 [SHOT ...]"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw
import te, chart
from render import mask, hook, face_at, Ctx
from shots import SETS

COLS = 12


def mouth_box(shot, f):
    """where the mouth is on screen at reel frame f (from the camera the build uses)"""
    scene, sid, a, b = te.SHOTS[shot]
    m = te.module(scene); hook(m)
    fc = face_at(shot, f) or SETS[shot][0]
    s = next(x for x in m.SHOTS if x["id"] == sid)
    t = (f - te.SCENE[scene][1]) / 30
    mv = m.MOVE[sid]
    if scene == "s4":
        z, fx, fy = m.camera(sid, s, t)
    else:
        z = mv[0] + (mv[1] - mv[0]) * m.ease((t - s["start"] + 0.2) / (s["end"] - s["start"] + 0.4)); fx, fy = mv[2], mv[3]
    fxs = m.FX.get(sid)
    if fxs is not None and fxs.drift:
        z += 0.01
    iw, ih = 1440, 2560
    cw, ch = iw / z, ih / z
    x = min(max(fx * iw - cw / 2, 0), iw - cw); y = min(max(fy * ih - ch / 2, 0), ih - ch)
    k = te.W / cw
    bx = fc["box"]
    return ((bx[0] + bx[2]) / 2 - x) * k, ((bx[1] + bx[3]) / 2 - y) * k, max((bx[2] - bx[0]) * k, (bx[3] - bx[1]) * k)


def main(path, shots):
    ch = json.load(open(te.VIDEO / "charts.json"))
    ph = [p for v in json.load(open(te.VIDEO / "phones.json")).values() for p in v]
    e = chart.env(chart.load())
    te.FINAL = te.Path(path)
    for shot in shots:
        c = {int(k): v for k, v in ch[shot].items()}
        lo, hi = min(c) - 4, max(c) + 5
        loud = np.percentile(e[int(lo / 30 * 100):int(hi / 30 * 100)], 95)
        cw, chh = 160, 130
        n = hi - lo
        rows = -(-n // COLS)
        sh = Image.new("RGB", (COLS * (cw + 4), rows * (chh + 74)), (18, 18, 18))
        d = ImageDraw.Draw(sh)
        for i, (f, fr) in enumerate(te.Posted(lo, hi)):
            mx, my, wd = mouth_box(shot, f)
            r = max(wd * 0.75, 45)
            x0, y0 = mx - r, my - r * chh / cw
            im = Image.fromarray(fr).crop((int(x0), int(y0), int(x0 + 2 * r), int(y0 + 2 * r * chh / cw))).resize((cw, chh), Image.LANCZOS)
            X, Y = (i % COLS) * (cw + 4), (i // COLS) * (chh + 74)
            sh.paste(im, (X, Y + 18))
            snd = " ".join(s for p, q, s in ph if q > f / 30 and p < (f + 1) / 30)
            d.text((X + 2, Y + 3), f"{f} {c.get(f, 'posted')} {snd}", fill=(255, 220, 120) if f in c else (140, 140, 140))
            for j in range(16):                       # voice level across this frame (dB -40..0)
                t = (f + j / 16) / 30
                v = e[min(int(t * 100), len(e) - 1)] - loud
                h = int(np.clip((v + 40) / 40, 0, 1.1) * 46)
                d.rectangle([X + j * 10, Y + chh + 68 - h, X + j * 10 + 8, Y + chh + 68], fill=(90, 200, 120))
        sh.save(te.TE / f"qa/mouths-{shot}.png")
        print(shot, sh.size)


if __name__ == "__main__":
    ch = json.load(open(te.VIDEO / "charts.json"))
    main(sys.argv[1], sys.argv[2:] or list(ch))
