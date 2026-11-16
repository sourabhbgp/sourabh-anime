"""Checks for the motion pilot (run via build_motion_pilot.py --checks). Writes work/checks/ and work/checks.json.

1. changed-pixel map (motion vs version A) per pilot shot; faces (eyes, brows, nose, mouth) must not change at all;
2. hair/hem tip travel per drawing (screen px on the 1080 frame) under 7 px, and the peak travel;
3. rain never on the eyes or mouth (max rain level in those boxes over the whole shot);
4. the rain clock: the same particles at the same scene time whatever shot asks, continuous through every join;
5. a phone-size sheet (360 px wide) of each pilot shot.
"""
import json
import numpy as np
from PIL import Image, ImageDraw
import layers as L

from shots import FACE_BOXES


def to_screen(B, name, box, pt):
    x0, y0, x1, y1 = B.crop_px(name, box)
    return (pt[0] - x0) / (x1 - x0) * B.W, (pt[1] - y0) / (y1 - y0) * B.H


def run(B):
    out = B.HERE / "work" / "checks"
    out.mkdir(parents=True, exist_ok=True)
    res = {}
    sheet = []
    for n, first in B.PILOT.items():
        s = B.vA.SHOTS[n - 1]
        a, b = B.shot_span(n)
        frames = [f / 24 for f in range(int(np.ceil(a * 24)), int(b * 24))]
        r = dict(shot=n, span=[round(a, 3), round(b, 3)], frames=len(frames))
        # 1 + 3: changed pixels and rain on faces, every 2nd frame
        changed_any = np.zeros((B.H, B.W), bool)
        face_changed, rain_face = 0, 0.0
        for t in frames[::2]:
            m, v = B.frame(t).astype(np.int16), B.frame(t, motion=False).astype(np.int16)
            ch = np.abs(m - v).sum(-1) > 6
            changed_any |= ch
            pw = [(nm, k) for nm, k in zip(s["plates"], B.vA.weights(s, t)) if k > 1e-4]
            rain = B.rain_rgb(s, t, pw).max(-1) if pw else None
            for nm, _k in pw:
                box = B.vA.FULL if nm in s["fixed"] else B.vA.plate_box(s, t, nm)
                for fb in FACE_BOXES.get(nm, []):
                    p0 = to_screen(B, nm, box, fb[:2])
                    p1 = to_screen(B, nm, box, fb[2:])
                    xs = slice(max(int(p0[0]), 0), min(int(p1[0]) + 1, B.W))
                    ys = slice(max(int(p0[1]), 0), min(int(p1[1]) + 1, B.H))
                    face_changed = max(face_changed, int(ch[ys, xs].sum()))
                    rain_face = max(rain_face, float(rain[ys, xs].max()))
        r["changed_pixels_any_frame"] = int(changed_any.sum())
        r["face_changed_pixels_max"] = face_changed
        r["rain_on_eyes_mouth_max_level"] = round(rain_face * 255, 1)
        mid = frames[len(frames) // 2]
        img = Image.fromarray(B.frame(mid)).convert("RGB")
        ov = np.asarray(img).astype(np.float32) * 0.45
        ov[changed_any] = ov[changed_any] * 0.3 + np.array([255, 40, 40]) * 0.7
        im = Image.fromarray(ov.astype(np.uint8))
        d = ImageDraw.Draw(im)
        t = mid
        for nm, k in zip(s["plates"], B.vA.weights(s, t)):
            if k <= 1e-4:
                continue
            box = B.vA.FULL if nm in s["fixed"] else B.vA.plate_box(s, t, nm)
            for fb in FACE_BOXES.get(nm, []):
                d.rectangle([to_screen(B, nm, box, fb[:2]), to_screen(B, nm, box, fb[2:])], outline=(0, 255, 0),
                            width=3)
        im.save(out / f"changed-shot{n:02d}.png")
        # 2: tip travel per drawing and the peak, screen px
        trav = []
        for nm in s["plates"]:
            c = B.cfg(nm)
            box = B.vA.plate_box(s, (a + b) / 2, nm)
            x0, y0, x1, y1 = B.crop_px(nm, box)
            scale = B.W / (x1 - x0)
            for fi, f in enumerate(c["flutters"]):
                hts = sorted({L.held_time(t) for t in frames})
                steps = [f.tip_travel(p, q) * scale for p, q in zip(hts, hts[1:])]
                peak = max(float(np.hypot(*f.field(ht))[f.box_alpha()].max()) for ht in hts) * scale
                trav.append(dict(plate=nm, layer=["hair", "hem"][fi] if nm == "S1-01" else "hair tips",
                                 max_step_px=round(max(steps), 2) if steps else 0, peak_travel_px=round(peak, 1)))
        r["tip_travel"] = trav
        # 5: phone sheet (3 frames)
        for t in (frames[len(frames) // 5], mid, frames[-len(frames) // 5]):
            sheet.append(Image.fromarray(B.frame(t)).resize((360, 640), Image.LANCZOS))
        res[f"shot{n}"] = r
        print(r)
    # 4: the rain clock
    t0 = 6.35
    a1 = L.rain_alpha(t0, B.W, B.H, "far")
    _ = L.rain_alpha(24.6, B.W, B.H, "far")
    a2 = L.rain_alpha(t0, B.W, B.H, "far")
    steps = [float(np.abs(L.rain_alpha(t + 1 / 24, B.W, B.H, "mid") - L.rain_alpha(t, B.W, B.H, "mid")).mean())
             for t in np.arange(2.0, 2.4, 1 / 24)]
    res["rain_clock"] = dict(same_particles_same_time=bool(np.array_equal(a1, a2)),
                             frame_to_frame_change_mean_range=[round(min(steps), 5), round(max(steps), 5)],
                             note="rain positions are a function of scene time only (layers.rain_alpha); a join "
                                  "only blends the shots' light and mattes, the drops keep falling")
    W3 = Image.new("RGB", (360 * 3, 640 * 3), (0, 0, 0))
    for i, im in enumerate(sheet):
        W3.paste(im, ((i % 3) * 360, (i // 3) * 640))
    W3.save(out / "phone-sheet.png")
    json.dump(res, open(B.HERE / "work" / "checks.json", "w"), indent=1)
    print(json.dumps(res["rain_clock"]))
