"""Agent C Scene 3 helpers: Codex crop/full edits -> registered, colour-matched, feathered patches (Scene 1 comp.py),
layer composition, seq writing with the outside-matte check."""
import json
import os
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
sys.path.insert(0, "projects/reel13-story-copy/s3anim/work-c")
import comp  # noqa: E402
from crops import BOX, FR, WC  # noqa: E402

TMP = tempfile.mkdtemp(prefix="s3c-")
SH = "projects/reel13-story-copy/s3anim/shots"


def uncrop(base, edit, key):
    """the crop edit pasted back into a full-size copy of base (base may be a path or PIL)."""
    box = BOX[key][0]
    B = (Image.open(base) if isinstance(base, str) else base).convert("RGB").copy()
    E = Image.open(edit).convert("RGB").resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS)
    B.paste(E, box[:2])
    return B


def patch(base, edit, zone, out, key=None, **kw):
    """base path/PIL; edit = crop edit (key given) or full-frame edit. Writes an RGBA patch (zero alpha outside zone)."""
    B = (Image.open(base) if isinstance(base, str) else base).convert("RGB")
    bp = os.path.join(TMP, "b.png")
    B.save(bp)
    ep = os.path.join(TMP, "e.png")
    (uncrop(B, edit, key) if key else Image.open(edit).convert("RGB").resize(B.size, Image.LANCZOS)).save(ep)
    comp.patch(bp, ep, zone, out, **kw)
    return out


def layer(P, rgba):
    q = np.asarray(Image.open(rgba).convert("RGBA") if isinstance(rgba, str) else rgba, np.float32)
    a = q[..., 3:4] / 255
    return P * (1 - a) + q[..., :3] * a


def compose(base, patches):
    P = np.asarray((Image.open(base) if isinstance(base, str) else base).convert("RGB"), np.float32)
    for p in patches:
        if p:
            P = layer(P, p)
    return Image.fromarray(np.uint8(np.clip(P + 0.5, 0, 255)))


def alpha_of(p):
    return np.asarray(Image.open(p).convert("RGBA"))[..., 3] > 0


def write_seq(sid, entries, plate, allowed):
    """entries: [(name, PIL image, from)]; allowed: bool mask where change is allowed. Asserts max diff <= 1 outside."""
    d = f"{SH}/{sid}"
    os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        if f.endswith(".png"):
            os.remove(os.path.join(d, f))
    P = np.asarray(Image.open(plate).convert("RGB"), np.int16)
    seq, saved = [], set()
    for name, im, t in entries:
        if name not in saved:
            A = np.asarray(im, np.int16)
            bad = (np.abs(A - P).max(2) > 1) & ~allowed
            assert not bad.any(), f"{name}: {int(bad.sum())} px changed outside the mattes"
            im.save(f"{d}/{name}.png")
            saved.add(name)
        seq.append({"img": f"{name}.png", "from": round(t, 3)})
    json.dump(seq, open(f"{d}/seq.json", "w"), indent=1)
    print(sid, len(saved), "drawings", len(seq), "entries")
