"""Checks for motion v1 (run: build_motion_v1.py --checks). Writes work/v1/checks/ and work/v1/checks.json.

Per shot:
1. faces: changed pixels (motion vs version A) on eyes, brows, nose and mouth = 0 on every frame where the shot is
   fully on screen; rain level there = 0 on every frame, joins included (every visible shot's rain counted). In a join
   the other shot's own picture (its leaves, rings, drips) mixes over the face as in version A's mix: listed apart;
2. picture stability: in plate space, pixels changed by the moving layers OUTSIDE the leaf / hair / hem layers
   (grown by their reach) = 0 (house, wall, gate, people never move);
3. tip travel per drawing (screen px, limit 7) and the peak travel, for leaves and for hair / hem;
4. visibility: screen pixels that differ between two drawings 0.5 s apart (skill: 30,000+ reads as wind);
5. rain in every frame: rain level on screen at every 3rd frame, the minimum over the shot;
6. the ending: zoom of the last shot's crop at 34.17, 34.67, 39.67 and the camera change between the last frames.
Plus a phone-size sheet (3 frames per shot) and a changed-pixel map per shot (picture only, rain off).
"""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import layers as L


def screen_box(B, name, box, fb):
    x0, y0, x1, y1 = B.crop_px(name, box)
    sx = lambda x: (x - x0) / (x1 - x0) * B.W
    sy = lambda y: (y - y0) / (y1 - y0) * B.H
    return (slice(max(int(sy(fb[1])), 0), min(int(sy(fb[3])) + 1, B.H)),
            slice(max(int(sx(fb[0])), 0), min(int(sx(fb[2])) + 1, B.W)))


def face_boxes(c, name):
    import shots as S
    return c.get("face_boxes") or S.FACE_BOXES.get(name, [])


def run(B):
    vA = B.vA
    out = getattr(B, "CHECK_DIR", B.HERE / "work" / "v1") / "checks"
    out.mkdir(parents=True, exist_ok=True)
    res, sheet = {}, []
    n_sh = len(vA.SHOTS)
    for s in vA.SHOTS:
        n = s["n"]
        a, b = B.shot_span(n)
        if n == n_sh:
            b = 39.67
        frames = [f / 24 for f in range(int(np.ceil(a * 24)), int(b * 24))]
        r = dict(shot=n, plates=s["plates"], span=[round(a, 3), round(b, 3)], frames=len(frames))
        face_changed, face_changed_join, rain_face, rain_min = 0, 0, 0.0, 9.0
        for i, t in enumerate(frames):
            if i % 2:
                continue
            act = B.active(t)
            keep_all = B.join_keep(act) if len(act) > 1 else None
            rain = np.zeros((B.H, B.W), np.float32)
            boxes = []
            for s2, k2, tc in act:
                pw = [(nm, k) for nm, k in zip(s2["plates"], vA.weights(s2, tc)) if k > 1e-4]
                rain += k2 * B.rain_rgb(s2, tc, t, pw, keep_all).max(-1)
                for nm, _k in pw:
                    cc = B.cfg(nm)
                    pm = np.clip(B.render_float(cc["person"], nm, vA.box_for(s2, tc, nm)), 0, 1) > 0.5
                    for fb in face_boxes(cc, nm):
                        boxes.append(screen_box(B, nm, vA.box_for(s2, tc, nm), fb) + (pm,))
            rain_min = min(rain_min, float(rain.mean()) * 255)
            for ys, xs, _pm in boxes:
                if ys.stop > ys.start and xs.stop > xs.start:
                    rain_face = max(rain_face, float(rain[ys, xs].max()))
            if i % 6 == 0 and boxes:
                m = np.asarray(B.frame(t), np.int16)
                v = np.asarray(B.frame(t, motion=False), np.int16)
                ch = np.abs(m - v).sum(-1) > 6
                for ys, xs, pm in boxes:              # only pixels ON the person (the box corners hold background)
                    n_ch = int((ch[ys, xs] & pm[ys, xs]).sum())
                    if len(act) == 1:
                        face_changed = max(face_changed, n_ch)
                    else:
                        face_changed_join = max(face_changed_join, n_ch)
        r["face_changed_pixels_max"] = face_changed
        r["face_changed_pixels_in_joins_max"] = face_changed_join   # the other shot's own picture mixing in
        r["rain_on_face_max_level"] = round(rain_face * 255, 1)
        r["rain_level_min_mean"] = round(rain_min, 3)
        # picture only: what moves, stability outside the layers, travel, visibility
        mid = frames[len(frames) // 2]
        tmid = min(mid, vA.SCENE_END - 1e-6) if n != n_sh else mid
        layers_out, stray_total = [], 0
        for nm in s["plates"]:
            c = B.cfg(nm)
            box = vA.box_for(s, tmid, nm)
            x0, _, x1, _ = B.crop_px(nm, box)
            scale = B.W / (x1 - x0)
            hts = sorted({L.held_time(t) for t in frames})
            allowed = np.zeros(c["plate"].shape[:2], bool)
            for lv, _f in c["leaves"]:
                allowed[lv.ys, lv.xs] = True
                steps = [lv.tip_travel(p, q) * scale for p, q in zip(hts, hts[1:])]
                layers_out.append(dict(plate=nm, layer="leaves", max_step_px=round(max(steps or [0]), 2),
                                       peak_travel_px=round(max(lv.peak(h) for h in hts[::4]) * scale, 1)))
            for fi, f in enumerate(c["flutters"]):
                y0, y1, bx0, bx1 = f.box
                allowed[y0:y1, bx0:bx1] |= nd.binary_dilation(f.alpha[y0:y1, bx0:bx1] > 0.02,
                                                              iterations=int(f.amp * 2 + 6))
                steps = [f.tip_travel(p, q) * scale for p, q in zip(hts, hts[1:])]
                peak = max(float(np.hypot(*f.field(h))[f.box_alpha()].max()) for h in hts[::4]) * scale
                layers_out.append(dict(plate=nm, layer="hair/hem", max_step_px=round(max(steps or [0]), 2),
                                       peak_travel_px=round(peak, 1)))
            base = c["plate"]
            for h in hts[::6]:
                pic = B.animated_plate(nm, h, weather=False).astype(np.int16)
                ch = np.abs(pic - np.clip(base + 0.5, 0, 255).astype(np.int16)).max(-1) > 3
                stray_total += int((ch & ~allowed).sum())
        r["moving_layers"] = layers_out
        r["stray_changed_pixels_outside_layers"] = stray_total
        # visibility: two drawings 0.5 s apart (picture only), screen px
        nm = [p for p, k in zip(s["plates"], vA.weights(s, tmid)) if k > 0.5][0]
        box = vA.box_for(s, tmid, nm)
        t2 = min(tmid + 0.5, b - 0.01)
        p1 = B.render_arr(B.animated_plate(nm, tmid, False), nm, box)
        p2 = B.render_arr(B.animated_plate(nm, t2, False), nm, box)
        d = np.abs(p1 - p2).max(-1) * 255 > 6
        r["visibility_changed_px_0p5s"] = int(d.sum())
        base = vA.render_plate(nm, box)
        chm = np.abs(p1 - base).max(-1) * 255 > 6
        ov = (np.asarray(B.frame(mid), np.float32) * 0.45)
        ov[chm | d] = ov[chm | d] * 0.3 + np.array([255, 40, 40]) * 0.7
        Image.fromarray(ov.astype(np.uint8)).resize((540, 960)).save(out / f"changed-shot{n:02d}.png")
        for t in (frames[len(frames) // 5], mid, frames[-len(frames) // 5]):
            sheet.append(Image.fromarray(B.frame(t)).resize((360, 640), Image.LANCZOS))
        res[f"shot{n}"] = r
        print(json.dumps(r), flush=True)
    # the ending
    s = vA.SHOTS[-1]
    zs = {str(t): round(vA.zoom(vA.box_for(s, t, s["plates"][-1])), 4) for t in (34.17, 34.67, 36.0, 39.67)}
    cam_steps = []
    for t in (34.5, 36.0, 39.6):
        f1 = np.asarray(B.frame(t, motion=False), np.int16)
        f2 = np.asarray(B.frame(t + 1 / 24, motion=False), np.int16)
        cam_steps.append(round(float(np.abs(f1 - f2).mean()), 3))
    res["ending"] = dict(zoom_of_match_frame=zs, camera_only_mean_change_between_frames=cam_steps,
                         match_frame_box_at_34_67=[round(v, 3) for v in vA.box_for(s, 34.67, s["plates"][-1])])
    print(json.dumps(res["ending"]))
    cols = 9
    rows = (len(sheet) + cols - 1) // cols
    sh = Image.new("RGB", (360 * cols, 640 * rows))
    for i, im in enumerate(sheet):
        sh.paste(im, ((i % cols) * 360, (i // cols) * 640))
    sh.save(out / "phone-sheet.png")
    json.dump(res, open(getattr(B, "CHECK_DIR", B.HERE / "work" / "v1") / "checks.json", "w"), indent=1)
