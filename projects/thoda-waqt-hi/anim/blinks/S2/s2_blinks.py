"""Scene 2 blinks: a PATCH module for the S2 slideshow builder (v10 and later). Only the eyes change.

    import sys; sys.path.insert(0, str(PROJ / "anim/blinks/S2")); import s2_blinks
    s2_blinks.install(globals())          # in the builder, after variant()/plate()/frame() exist, before main()

What it does: wraps the builder's variant(name, t) and plate(name). On a scheduled 24 fps frame the plate gets a new
variant name "blink|<plate>|<who>:<state>,...|<inner variant>", built from the inner variant (Mom's mouths, the sobs
drawing, the window layer: whatever the builder already makes) with the lid patch (<plate>-<who>-<half|closed>.png,
RGBA at the face crop of boxes.json) laid on top. S2-12ab (shots 3 and 5) is the canvas of S2-12b with S2-12a pasted
over the eyes: there the lids go on S2-12a before the canvas is built.
Times follow the builder's f24() (the patches are timed in 24 fps frames; 30 fps uses the covering 24 fps frame).
Schedule and reasons: anim/blinks/PLAN-v2.md (v11; PLAN.md = the old 10).
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
BOXES = json.loads((HERE / "boxes.json").read_text())

N = ["half", "closed", "closed", "half"]                                  # natural blink: 4 drawn frames (0.17 s)
SLOW = ["half", "half", "closed", "closed", "closed", "closed", "half", "half"]   # slow blink: taking it in (0.33 s)

# v11 (Sourabh 2026-11-17 "too many; blink when a change of frame needs it"): plan in ../PLAN-v2.md.
# Only (1) the ONE expressive slow blink and (2) lids shut ACROSS the two face-on-face soft cuts, so no doubled eyes
# show in the dissolve: the lids close on the old picture and open on the new one. No idle blinks.
C = "closed"
# (builder plate name, who, first 24 fps frame, pattern, why)
EVENTS = [
    ("S2-12ab", "him", 270, SLOW, "shot 3 eyes filling: the ONE expressive slow blink, 0.9 s after the held breath 10.36"),
    # join 16.70 (soft 8 fr, blend f397 to f404): his big face > the two-shot. Eyes close on her last step, open on
    # her sitting beside him (bed creak 16.87): the time jump happens while they are shut
    ("S2-12ab", "him", 396, ["half"] + [C] * 8, "join 16.70 out: closes on 12b, shut through the dissolve"),
    ("S2-14a", "him", 397, [C] * 8 + ["half"], "join 16.70 in: shut under the dissolve, half 16.875, open 16.92"),
    # join 20.17 (soft 8 fr, blend f481 to f488): 14b > 16a, the same two faces 1.34x closer. Both pairs of eyes shut
    # through the dissolve (no doubled eyes); she opens first, he 1 frame later (not in sync); her hand lands meanwhile
    ("S2-14b", "mom", 480, ["half"] + [C] * 8, "join 20.17 out: Mom closes on 14b"),
    ("S2-16a", "mom", 481, [C] * 8 + ["half"], "join 20.17 in: Mom shut under the dissolve, half 20.375, open 20.42"),
    ("S2-14b", "him", 479, ["half"] + [C] * 9, "join 20.17 out: he closes 1 frame before her"),
    ("S2-16a", "him", 481, [C] * 9 + ["half"], "join 20.17 in: he opens 1 frame after her (half 20.417, open 20.46)"),
]

LID_SRC = {"S2-12ab": "S2-12a", "S2-14b": "S2-14a"}   # where the lids are drawn (14b eyes = 14a eyes, 0 px shift)


def schedule():
    """{(plate, f24): {who: state}}"""
    by = {}
    for p, who, f0, pat, _ in EVENTS:
        for i, st in enumerate(pat):
            by.setdefault((p, f0 + i), {})[who] = st
    return by


SCHED = schedule()
_patch = {}


def patch(src, who, st):
    k = (src, who, st)
    if k not in _patch:
        a = np.asarray(Image.open(HERE / f"{src}-{who}-{st}.png").convert("RGBA"), np.float32)
        _patch[k] = (a[..., :3], a[..., 3:] / 255.0)
    return _patch[k]


def lay_lids(img, src, states):
    """img: PIL RGB of plate src (plate px). Returns a new PIL image with the lids of every person in states."""
    out = np.asarray(img.convert("RGB"), np.float32).copy()
    for who, st in states.items():
        x, y, s = BOXES[f"{src}|{who}"]
        rgb, al = patch(src, who, st)
        reg = out[y:y + s, x:x + s]
        h, w = reg.shape[:2]
        out[y:y + h, x:x + w] = reg * (1 - al[:h, :w]) + rgb[:h, :w] * al[:h, :w]
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))


def install(g):
    """g = the builder's globals() (or its module.__dict__)."""
    _variant, _plate = g["variant"], g["plate"]
    f24, cache, inner_box = g["f24"], g["_cache"], g["_inner"]

    def canvas_12(states):
        """The builder's _canvas_12 with the lids laid on S2-12a first (same numbers as the builder)."""
        b = Image.open(g["frame_path"]("S2-12b")).convert("RGB")
        a = lay_lids(Image.open(g["frame_path"]("S2-12a")).convert("RGB"), "S2-12a", states)
        ox, oy, bw, bh = inner_box(b)
        S, BOX = g["CANVAS_SCALE"], g["BOX_12A"]
        big = b.resize((round(b.size[0] * S), round(b.size[1] * S)), Image.LANCZOS)
        x0, y0 = round((ox + bw * BOX[0] / 100) * S), round((oy + bh * BOX[1] / 100) * S)
        w = round(bw * BOX[2] / 100 * S)
        h = round(w * a.size[1] / a.size[0])
        a2 = a.resize((w, h), Image.LANCZOS)
        m = Image.new("L", (w, h), 0)
        f = 48
        m.paste(255, (f, f, w - f, h - f))
        m = m.filter(ImageFilter.GaussianBlur(f / 2.5))
        big.paste(a2, (x0, y0), m)
        return big

    def variant(name, t):
        v = _variant(name, t)
        st = SCHED.get((name, f24(t)))
        if not st:
            return v
        return "blink|" + name + "|" + ",".join(f"{w}:{s}" for w, s in sorted(st.items())) + "|" + v

    def plate(name):
        if not name.startswith("blink|"):
            return _plate(name)
        if name not in cache:
            _, base, sts, inner = name.split("|", 3)
            states = dict(kv.split(":") for kv in sts.split(","))
            if base == "S2-12ab":
                im = canvas_12(states)
            else:
                im = lay_lids(_plate(inner)[0], LID_SRC.get(base, base), states)
            cache[name] = (im, *inner_box(im))
        return cache[name]

    g["variant"], g["plate"] = variant, plate
    g["BLINKS"] = EVENTS
    return EVENTS
