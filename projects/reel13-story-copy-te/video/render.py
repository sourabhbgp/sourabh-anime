#!/usr/bin/env python3
"""Draw the Telugu mouths: for every charted frame whose mouth differs from the posted drawing's, run the Hindi build
with the mouth swapped, and lay ONLY the mouth mask over poora-final's own frame. Frames are cached by (frame, shape).
  render.py [SHOT ...]      reads video/charts.json {shot: {frame: shape}}; writes WORK/<shot>/f<frame>-<shape>.png"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
import te
from shots import SETS

WORK = Path("/private/tmp/poora-te-frames")
MADE = te.TE / "video/made"                 # shapes drawn for the dub (full HD drawing of the shot), if any


def face_at(shot, f):
    for fc in SETS[shot]:
        if fc["f"][0] <= f < fc["f"][1]:
            return fc
    return None


_IM = {}


def donor(fc, shape):
    p = te.HI / fc["dir"] / f"{fc[shape]}-hd.png"
    q = MADE / f"{fc[shape]}-hd.png"
    p = q if q.exists() else p
    if p not in _IM:
        _IM[p] = Image.open(p).convert("RGB")
    return p, _IM[p]


_MASK = {}


def mask(shot, fc, extra=()):
    key = (shot, fc["name"])
    if key in _MASK:
        return _MASK[key]
    ims = [donor(fc, k)[1] for k in "CSEAOPQBNhkxy" if k in fc] + [Image.open(p).convert("RGB") for p in extra]
    x0, y0, x1, y1 = fc["box"]
    c = [np.asarray(i.crop(fc["box"]), np.int16) for i in ims]
    u = np.zeros(c[0].shape[:2], bool)
    for a in c[1:]:
        u |= np.abs(a - c[0]).max(2) > 12
    u = ndimage.binary_opening(u, iterations=1) | ndimage.binary_closing(u, iterations=3) & u
    u = ndimage.binary_dilation(u, iterations=6)
    u = ndimage.binary_fill_holes(u)
    m = ndimage.gaussian_filter(u.astype(np.float32), 2.2)
    e = np.minimum.reduce([np.arange(m.shape[1])[None], np.arange(m.shape[1])[::-1][None]]) / 6.0      # never past the box
    e2 = np.minimum.reduce([np.arange(m.shape[0])[:, None], np.arange(m.shape[0])[::-1][:, None]]) / 6.0
    m = m * np.clip(e, 0, 1) * np.clip(e2, 0, 1)
    full = np.zeros((ims[0].size[1], ims[0].size[0]), np.uint8)
    full[y0:y1, x0:x1] = np.clip(m * 255, 0, 255).astype(np.uint8)
    _MASK[key] = Image.fromarray(full)
    return _MASK[key]


class Ctx:
    on = None            # (shot, sid, face, shape)
    pm = None            # plate-space mask waiting for the camera
    mv = None            # the mask through the camera (union over a frame's renders)
    geo = None           # camera box of the talking shot


def hook(m):
    if hasattr(m, "_te"):
        return
    m._te = True
    base0, view0 = m.base, m.view

    def base(s, t):
        im = base0(s, t)
        Ctx.pm = None
        if Ctx.on and s["id"] == Ctx.on[1]:
            shot, sid, fc, shape = Ctx.on
            mk = mask(shot, fc)
            Ctx.pm = mk
            im = Image.composite(donor(fc, shape)[1], im, mk)
        return im

    def view(im, z, fx, fy):
        out = view0(im, z, fx, fy)
        if Ctx.pm is not None and Ctx.pm.size == im.size:
            mv = view0(Ctx.pm, z, fx, fy)
            Ctx.mv = mv if Ctx.mv is None else Image.fromarray(np.maximum(np.asarray(Ctx.mv), np.asarray(mv)))
            Ctx.pm = None
        return out
    m.base, m.view = base, view


def posted_img(m, sid, t):
    """the drawing the posted build shows at t (None while it crossfades two drawings)"""
    ent = m.SEQ[sid]
    k = max([i for i, e in enumerate(ent) if e[1] <= t + 0.5 / te.FPS] or [0])
    return Path(ent[k][0])


def draw(shot, chart):
    scene, sid, a, b = te.SHOTS[shot]
    m = te.module(scene)
    hook(m)
    f0 = te.SCENE[scene][1]
    out = WORK / shot
    out.mkdir(parents=True, exist_ok=True)
    want = {}
    for f, shape in chart.items():
        fc = face_at(shot, f)
        if fc is None:
            raise SystemExit(f"{shot}: frame {f} charted outside every face")
        p, _ = donor(fc, shape)
        if posted_img(m, sid, (f - f0) / te.FPS).name == p.name:
            continue                                  # the posted frame already has this mouth
        want[f] = (fc, shape)
    need = {f: v for f, v in want.items() if not (out / f"f{f:04d}-{v[1]}.png").exists()}
    if need:
        Ctx.on = None
        te.prime(m, te.neighbours(m, sid))
        lo, hi = min(need), max(need) + 1
        for f, ref in te.Posted(lo, hi):
            if f not in need:
                continue
            fc, shape = need[f]
            Ctx.on, Ctx.mv, Ctx.pm = (shot, sid, fc, shape), None, None
            new = np.asarray(m.frame_at((f - f0) / te.FPS), np.float32)
            Ctx.on = None
            mv = np.asarray(Ctx.mv, np.float32) / 255
            ys, xs = np.where(mv > 0.01)
            y0, y1, x0, x1 = max(ys.min() - 14, 0), ys.max() + 15, max(xs.min() - 14, 0), xs.max() + 15
            r, n, mm = ref[y0:y1, x0:x1].astype(np.float32), new[y0:y1, x0:x1], mv[y0:y1, x0:x1]
            ring = mm < 0.01
            off = np.median((r - n)[ring], axis=0)    # the posted encodes' small brightness step
            res = ref.copy()
            res[y0:y1, x0:x1] = np.clip(r + (n + off - r) * mm[..., None] + 0.5, 0, 255).astype(np.uint8)
            Image.fromarray(res).save(out / f"f{f:04d}-{shape}.png", compress_level=1)
    print(shot, len(chart), "charted,", len(want), "changed,", len(need), "drawn now", flush=True)
    return {f: str(out / f"f{f:04d}-{v[1]}.png") for f, v in want.items()}


if __name__ == "__main__":
    ch = json.load(open(te.VIDEO / "charts.json"))
    man = te.VIDEO / "changed.json"
    res = json.load(open(man)) if man.exists() else {}
    for s in sys.argv[1:] or list(ch):
        res[s] = draw(s, {int(k): v for k, v in ch[s].items()})
        json.dump(res, open(man, "w"), indent=0)
