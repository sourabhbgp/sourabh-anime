"""v2 visibility check of HIS HAIR and the whole wind, at full size and at phone size (run with .venv-parler).

Per shot: screen pixels that change between two drawings 0.5 s apart (picture only, no rain), counted
- on his hair only (the hair layer grown by its reach, through the camera), and on the whole frame;
- at 1080 x 1920 and at phone size 360 x 640 (both drawings shrunk first, then compared).
Also the largest change over the shot (calmest vs strongest drawing). Writes work/v2/hair-vis.json and
work/v2/checks/hair-phone-shotNN.png (calm | strong | changed map, phone size, cropped on his head).
"""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import build_motion_v2 as B
import layers as L

vA = B.vA
OUT = B.CHECK_DIR
(OUT / "checks").mkdir(parents=True, exist_ok=True)
PH = (360, 640)


def pic(name, t, box):
    return (np.clip(B.render_arr(B.animated_plate(name, t, False), name, box), 0, 1) * 255).astype(np.uint8)


def changed(a, b, thr=6):
    return np.abs(a.astype(np.int16) - b.astype(np.int16)).max(-1) > thr


def small(a):
    return np.asarray(Image.fromarray(a).resize(PH, Image.LANCZOS))


res = {}
n_sh = len(vA.SHOTS)
for s in vA.SHOTS:
    n = s["n"]
    a, b = B.shot_span(n)
    if n == n_sh:
        b = 39.67
    frames = [f / 24 for f in range(int(np.ceil(a * 24)), int(b * 24))]
    mid = frames[len(frames) // 2]
    tmid = min(mid, vA.SCENE_END - 1e-6) if n != n_sh else mid
    nm = [p for p, k in zip(s["plates"], vA.weights(s, tmid)) if k > 0.5][0]
    c = B.cfg(nm)
    box = vA.box_for(s, tmid, nm)
    hm = c.get("hair_mask")
    hair_s = None
    if hm is not None:
        reach = nd.binary_dilation(hm > 0.3, iterations=12).astype(np.float32)
        hair_s = B.render_float(reach, nm, box) > 0.5
    t2 = min(tmid + 0.5, b - 0.01)
    p1, p2 = pic(nm, tmid, box), pic(nm, t2, box)
    d = changed(p1, p2)
    ds = changed(small(p1), small(p2))
    # calmest vs strongest drawing inside the shot (by the hair's gust)
    hts = sorted({L.held_time(t) for t in frames})
    lo, hi = min(hts, key=L.hair_gust), max(hts, key=L.hair_gust)
    q1, q2 = pic(nm, lo, box), pic(nm, hi, box)
    e = changed(q1, q2)
    es = changed(small(q1), small(q2))
    r = dict(shot=n, plate=nm, his_hair=hm is not None,
             frame_changed_0p5s=int(d.sum()), frame_changed_0p5s_phone=int(ds.sum()),
             frame_changed_calm_vs_strong=int(e.sum()), frame_changed_calm_vs_strong_phone=int(es.sum()))
    if hair_s is not None:
        hs = np.asarray(Image.fromarray(hair_s.astype(np.uint8) * 255).resize(PH)) > 127
        r.update(hair_changed_0p5s=int((d & hair_s).sum()), hair_changed_0p5s_phone=int((ds & hs).sum()),
                 hair_changed_calm_vs_strong=int((e & hair_s).sum()),
                 hair_changed_calm_vs_strong_phone=int((es & hs).sum()))
        ys, xs = np.nonzero(hs)
        if len(ys):
            pad = 30
            bx = (max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, PH[0]), min(ys.max() + pad, PH[1]))
            m = (es * 255).astype(np.uint8)
            tiles = [Image.fromarray(small(q1)).crop(bx), Image.fromarray(small(q2)).crop(bx),
                     Image.fromarray(m).convert("RGB").crop(bx)]
            k = 2
            tiles = [t.resize((t.width * k, t.height * k), Image.NEAREST) for t in tiles]
            sh = Image.new("RGB", (sum(t.width for t in tiles) + 12, tiles[0].height), (255, 0, 255))
            x = 0
            for t in tiles:
                sh.paste(t, (x, 0))
                x += t.width + 6
            sh.save(OUT / "checks" / f"hair-phone-shot{n:02d}.png")
    res[f"shot{n}"] = r
    print(json.dumps(r), flush=True)
json.dump(res, open(OUT / "hair-vis.json", "w"), indent=1)
