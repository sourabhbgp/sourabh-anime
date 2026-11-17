"""Scene 3 FRIENDS: a PATCH module for the S3 slideshow builder (build_slideshow_v5.py), installed AFTER the faces
patch (anim/S3/faces/s3_faces.py). Only the friends' mouths change (README.md):
  S3-06   B lip flap on his murmur (2 states), A answers once (his giggle, 2 states)
  S3-08a/b B lip flap on his story (4 states), A's laugh moves (4 states: grin, small, mid, his drawn laugh)
  S3-12   B lip flap on his murmur (2 states)

    sys.path.insert(0, str(HERE / "friends")); import friends
    friends.install(globals())    # after s3_faces.install(globals())

install() wraps the builder's render_shot(s, t) (records t), plate(name) and walk_plate(t) (S3-06 with his walk):
the friends' mouth patches go on the PLATE in plate px, before the layers and the camera crop, like the faces patch.
Timed in 24 fps frames (f24): 30 fps uses the covering 24 fps frame. paint(name, t, pil) for other builders.
"""
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
META = json.loads((HERE / "boxes.json").read_text())          # face: plates, box [x, y, size], files per state
CH = json.loads((HERE / "states.json").read_text())
CHARTS, REST = CH["charts"], CH["rest"]
BY_PLATE = {}
for _face, _m in META.items():
    for _p in _m["plates"]:
        BY_PLATE.setdefault(_p, []).append(_face)


def f24(t):
    return int(math.floor(t * 24 + 1e-6))


def state_at(face, t):
    c = CHARTS.get(face)
    if c is None:
        return REST[face]
    i = f24(t) - c["first_frame"]
    return c["states"][i] if 0 <= i < len(c["states"]) else REST[face]


ENABLED = True                     # check.py switches it off for the unpatched side


def paint_key(name, t):
    faces = BY_PLATE.get(name)
    if not faces or not ENABLED:
        return None
    k = tuple((f, state_at(f, t)) for f in faces if META[f]["files"][state_at(f, t)] is not None)
    return k or None


_patch = {}


def _rgba(fn):
    if fn not in _patch:
        a = np.asarray(Image.open(HERE / "mouths" / fn).convert("RGBA"), np.float32)
        _patch[fn] = (a[..., :3], a[..., 3:] / 255.0)
    return _patch[fn]


def paint(name, t, im, key=None):
    """im: PIL RGB plate. Returns the painted PIL image, or None when nothing changes at t."""
    k = key if key is not None else paint_key(name, t)
    if k is None:
        return None
    out = np.asarray(im.convert("RGB"), np.float32).copy()
    for face, st in k:
        x, y, s = META[face]["box"]
        rgb, al = _rgba(META[face]["files"][st])
        reg = out[y:y + s, x:x + s]
        out[y:y + s, x:x + s] = reg * (1 - al) + rgb * al
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))


def install(g):
    """g = the builder's globals(). Wraps render_shot, plate and (if present) walk_plate."""
    _plate, _render_shot, inner_box = g["plate"], g["render_shot"], g["_inner"]
    _walk = g.get("walk_plate") if g.get("WALK") is not None else None
    now = [None]
    cache = {}

    def render_shot(s, t):
        now[0] = t
        try:
            return _render_shot(s, t)
        finally:
            now[0] = None

    def painted(name, base_tuple, tag):
        t = now[0]
        if t is None:
            return base_tuple
        k = paint_key(name, t)
        if k is None:
            return base_tuple
        ck = (name, tag, k)
        if ck not in cache:
            if len(cache) > 64:
                cache.clear()
            im = paint(name, t, base_tuple[0], k)
            cache[ck] = ((im, *inner_box(im)), base_tuple)     # keeps the base alive while cached
        return cache[ck][0]

    def plate(name):
        base = _plate(name)
        return painted(name, base, ("plate", id(base[0])))

    g["plate"], g["render_shot"] = plate, render_shot
    if _walk is not None:
        def walk_plate(t):
            base, ex = _walk(t)
            return painted("S3-06", base, ("walk", id(base[0]))), ex
        g["walk_plate"] = walk_plate
    g["S3_FRIENDS"] = CHARTS
    return CHARTS
