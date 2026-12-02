"""Shot 05 made patches (fix round 1): settle3/settle5 = the back-view figure (t5a) moved down 3 / 5 px as one piece
(no part warp); the thin strip it uncovers comes from raw/cleanbg.png (Codex: 05a with the big boy removed).
Run after `build.py patches 05` (needs p/t5a.png). k1 (background kids) is cut in this script too."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
from specs import BODY05  # noqa: E402

D = "projects/reel13-story-copy/s1anim/shots/05"
pl = "projects/reel13-story-copy/board/frames/S1-05a.png"
# kids: shoulders hunched with the laugh; the white shake marks Codex added are cut out of the matte
P = np.asarray(Image.open(pl).convert("RGB"), np.float32)
comp.patch(pl, f"{D}/raw/k1.png", [[338, 598, 586, 752]], f"{D}/p/k1.png", thr=16, grow=5, feather=3)
q = np.array(Image.open(f"{D}/p/k1.png"))
marks = ndi.binary_dilation((q[..., :3].astype(np.float32).min(2) > 175) & (P.min(2) < 160), iterations=3)
q[..., 3] = (q[..., 3] * (1 - ndi.gaussian_filter(marks.astype(np.float32), 1.5).clip(0, 1))).astype(np.uint8)
Image.fromarray(q, "RGBA").save(f"{D}/p/k1.png")
# the tiffin stack's own pixels (saturated red/yellow/blue plus outline) stay the plate's; everything else in the
# big boy's box comes from the edit (a box exclusion left a plate rectangle of his old shirt around the stack)
BOX = [[430, 500, 941, 1012]]
st = comp.zone_mask(P.shape, [[650, 850, 870, 1012]]) & ((P.max(2) - P.min(2)) > 60)
st = ndi.binary_fill_holes(ndi.binary_closing(st, iterations=4))
lab, n = ndi.label(st)
st = lab == 1 + int(np.argmax(ndi.sum(st, lab, range(1, n + 1))))
st = ndi.binary_dilation(st, iterations=2)
keep = 1 - ndi.gaussian_filter(st.astype(np.float32), 0.8).clip(0, 1)
for t in ["i1a", "i2b", "i3a", "i4a", "t5a", "cleanbg"]:
    comp.patch(pl, f"{D}/raw/{t}.png", BOX, f"{D}/p/{t}.png", edge=True, full=(t == "cleanbg"))
    q = np.array(Image.open(f"{D}/p/{t}.png"))
    q[..., 3] = (q[..., 3] * keep).astype(np.uint8)
    Image.fromarray(q, "RGBA").save(f"{D}/p/{t}.png")
BODY05 = BOX
# settle
T = np.asarray(comp.compose(pl, [f"{D}/p/t5a.png"]), np.float32)
C = np.asarray(comp.compose(pl, [f"{D}/p/cleanbg.png"]), np.float32)
Z = comp.zone_mask(P.shape, BODY05)
Fm = (ndi.gaussian_filter(np.abs(T - C).max(2), 1.5) > 28) & Z
Fm |= (T.max(2) < 75) & comp.zone_mask(P.shape, [[560, 500, 880, 720]])      # the black hair against the dark board
Fm = ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing(Fm, iterations=8)), iterations=2)
lab, n = ndi.label(Fm)
Fm = lab == 1 + int(np.argmax(ndi.sum(Fm, lab, range(1, n + 1))))
Fm = ndi.binary_fill_holes(ndi.binary_dilation(Fm, iterations=3)) & ~st
for d in (3, 5):
    S = T.copy()
    Fs = np.zeros_like(Fm)
    Fs[d:] = Fm[:-d]
    rev = Fm & ~Fs
    S[rev] = C[rev]
    S[d:][Fm[:-d]] = T[:-d][Fm[:-d]]
    m = (Fm | Fs) & Z
    a = ndi.gaussian_filter(ndi.binary_dilation(m, iterations=2).astype(np.float32), 1.2)
    a[~Z] = 0
    a = a * keep                    # the tiffin stack always stays the plate's
    Image.fromarray(np.dstack([np.clip(S, 0, 255), a * 255]).astype(np.uint8), "RGBA").save(f"{D}/p/settle{d}.png")
    print(f"settle{d}: figure px {int(Fm.sum())}, revealed px {int(rev.sum())}")
