"""Agent B Scene 2 helpers on top of Scene 1's comp.py (s1anim/tools-b/comp.py: register, colour match, matte).
patchcrop(base, edit_crop, key, zone, out): register a Codex CROP edit to the same crop of base, cut a feathered
patch inside zone (plate px), save a full-size RGBA (zero alpha outside the zone)."""
import os
import sys
import tempfile

import numpy as np
from PIL import Image

sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
from crops import BOX  # noqa: E402

TMP = tempfile.mkdtemp(prefix="s2b-")


def patchcrop(base, edit, key, zone, out, **kw):
    box = BOX[key][0]
    w, h = box[2] - box[0], box[3] - box[1]
    pc, ec, oc = (os.path.join(TMP, n) for n in ("p.png", "e.png", "o.png"))
    Image.open(base).convert("RGB").crop(box).save(pc)
    Image.open(edit).convert("RGB").resize((w, h), Image.LANCZOS).save(ec)
    zc = [[x0 - box[0], y0 - box[1], x1 - box[0], y1 - box[1]] for x0, y0, x1, y1 in zone]
    comp.patch(pc, ec, zc, oc, **kw)
    W, H = Image.open(base).size
    full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    full.paste(Image.open(oc), box[:2])
    full.save(out)
    return out


def regcrop(base, edit, key, out, zone=None, identity=False):
    """the whole Codex crop edit, registered to base's crop, pasted into a full-size copy of base (no matte)."""
    box = BOX[key][0]
    w, h = box[2] - box[0], box[3] - box[1]
    P = np.asarray(Image.open(base).convert("RGB").crop(box), np.float32)
    Ei = Image.open(edit).convert("RGB").resize((w, h), Image.LANCZOS)
    Z = np.zeros(P.shape[:2], bool)
    for x0, y0, x1, y1 in (zone or []):
        Z[y0 - box[1]:y1 - box[1], x0 - box[0]:x1 - box[0]] = True
    err, s, dx, dy = (0.0, 1.0, 0, 0) if identity else comp.register(P, np.asarray(Ei, np.float32), Z)
    E = comp.warp(Ei, s, dx, dy, (w, h))
    B = Image.open(base).convert("RGB")
    B.paste(E, box[:2])
    B.save(out)
    print(f"{out}: reg err {err:.2f} s {s:.3f} d ({dx:+.1f},{dy:+.1f})")
    return out


def compose(base, layers, out=None):
    """layers: list of (rgb image path or PIL, alpha float array HxW) or RGBA patch paths."""
    P = np.asarray(Image.open(base).convert("RGB") if isinstance(base, str) else base, np.float32)
    for L in layers:
        if isinstance(L, str):
            q = np.asarray(Image.open(L).convert("RGBA"), np.float32)
            a, rgb = q[..., 3:4] / 255, q[..., :3]
        else:
            rgb, a = L
            rgb = np.asarray(Image.open(rgb).convert("RGB") if isinstance(rgb, str) else rgb, np.float32)
            a = a[..., None]
        P = P * (1 - a) + rgb * a
    im = Image.fromarray(np.uint8(np.clip(P + 0.5, 0, 255)))
    if out:
        im.save(out)
    return im
