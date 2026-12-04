"""r6 QA art fixes: paste Codex edits back onto the approved plates in soft-edged boxes/mattes.
Outputs to art/r6/out/<frame>.png (then copied into the board slots)."""
import sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
B = 'projects/reel14-darwaza/board/frames'
A = 'projects/reel14-darwaza/art/r6'
O = f'{A}/out'; os.makedirs(O, exist_ok=True)

def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def save(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)
def boxmask(shape, boxes, feather):
    m = np.zeros(shape[:2], np.float32)
    for x0, y0, x1, y1 in boxes: m[y0:y1, x0:x1] = 1
    return ndi.gaussian_filter(m, feather)[..., None] if feather else m[..., None]
def blend(base, top, m): return base * (1 - m) + top * m

# 1. trolley to his left (b2, b3): new-trolley box + old-trolley box from the edit
for fid, raw, boxes in [
    ('S2S3-b2', 'b2-raw2', [(215, 0, 452, 752), (792, 0, 941, 700)]),
    ('S2S3-b3', 'b3-raw2', [(0, 0, 206, 1010), (733, 0, 941, 1000)]),
]:
    o, r = load(f'{B}/{fid}.png'), load(f'{A}/{raw}.png')
    save(blend(o, r, boxmask(o.shape, boxes, 5)), f'{O}/{fid}.png')

# 3. tease eyes: one eyes+brows patch from the 03b edit onto 03b and 03b-m-closed
r = load(f'{A}/03b-raw2.png')
for fid in ['S3-03b', 'S3-03b-m-closed']:
    o = load(f'{B}/{fid}.png')
    out = blend(o, r, boxmask(o.shape, [(268, 730, 414, 820)], 4))
    # keep it LIGHT (Sourabh: not crying): the edit's blue pooled band goes half back to the plate
    hsv = np.asarray(Image.fromarray(r.astype(np.uint8)).convert('HSV')).astype(np.float32)
    H, S = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255
    wet = ((H > 165) & (H < 235) & (S > 0.12)).astype(np.float32)
    wet[:765] = 0; wet[815:] = 0; wet[:, :268] = 0; wet[:, 414:] = 0
    wet = ndi.gaussian_filter(ndi.binary_dilation(wet > 0, iterations=1).astype(np.float32), 1.0)[..., None]
    out = blend(out, o * 0.5 + out * 0.5, wet)
    save(out, f'{O}/{fid}.png')

# 4. eyeline 05a: irises only (eyes box, brows excluded)
o, r = load(f'{B}/S3-05a.png'), load(f'{A}/05a-raw2.png')
save(blend(o, r, boxmask(o.shape, [(272, 760, 424, 816)], 3)), f'{O}/S3-05a.png')

# 2. feet shot re-plated: hand-free plate above the threshold, the original frame below it,
#    the original arm/hand pasted over the plate with a colour matte (same plate for 02b and 02c)
plate = load(f'{A}/02-plate.png')
SEAM = 840  # just under the threshold strip's lower edge
for fid in ['S3-02b', 'S3-02c']:
    o = load(f'{B}/{fid}.png')
    h, w = o.shape[:2]
    yy = np.arange(h, dtype=np.float32)[:, None, None]
    below = np.clip((yy - SEAM) / 8.0, 0, 1)  # 0 above, 1 from SEAM+8
    hsv = np.asarray(Image.fromarray(o.astype(np.uint8)).convert('HSV')).astype(np.float32)
    H, S, V = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255, hsv[..., 2] / 255
    skin = (H > 12) & (H < 42) & (S > 0.22) & (V > 0.80)
    denim = (H > 190) & (H < 245) & (S > 0.18)
    cuff = (H > 38) & (H < 60) & (S > 0.45) & (V > 0.65)
    cand = skin | denim | cuff
    cand[:, :430] = False
    cand = ndi.binary_closing(cand, iterations=3)
    cand = ndi.binary_fill_holes(cand)
    lab, n = ndi.label(cand)
    sizes = ndi.sum(cand, lab, range(1, n + 1))
    core = np.zeros_like(cand)
    for i, s in enumerate(sizes, 1):
        if s > 20000: core |= lab == i
    # grow only into the dark ink outline around the arm, never into the light wall/floor
    dark = V < 0.55
    keep = core.copy()
    for _ in range(5):
        keep |= ndi.binary_dilation(keep) & dark
    keep = ndi.binary_dilation(keep, iterations=1)
    arm = ndi.gaussian_filter(keep.astype(np.float32), 0.8)[..., None]
    save((keep * 255).astype(np.uint8)[..., None].repeat(3, 2).astype(np.float32), f'{O}/{fid}-armmask.png')
    top = blend(plate, o, arm)
    save(blend(top, o, below), f'{O}/{fid}.png')
print('ok')
