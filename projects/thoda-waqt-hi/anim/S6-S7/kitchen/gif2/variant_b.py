"""gif2 variant B (worker kgif2): his torso + right arm PIXELS from the video (kvid3 Va s777, on disk; no new runs),
below the neck only. Head/face = P1 locked + the gif2 lip sync; room, counter, legs, stove, kadhai, her = the gif2 frame.
Timing: moves/kvid3/timeline.json "a" (the clip already retimed on twos through reach 10.4, tap 10.9, bite 11.7).
Matte: where the registered video frame differs from the clean room (lock/clean.png) inside his torso+arm zone, below
the neck line, faces excluded; where P1/the GIF had his body and the video shows room: the clean room. Colour: the
video body is mean/std matched to P1's jacket per channel (one fit, all frames).
  PY variant_b.py   -> frames24-B/NNNN.png
"""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.argv = [sys.argv[0], "noshoulder"]
sys.path.insert(0, str(HERE))
import build_gif2 as B      # noqa: E402  (lips + faces2 installed, no shoulder)
import shoulder as SH       # noqa: E402
BG = B.BG
PW, PH = BG.PW, BG.PH
yy, xx = BG.yy, BG.xx
TL = SH.TL
V = SH.video()
# register the video's room onto P1 (one affine for the clip: its camera is static)
room = ((~BG.PEOPLE) * 255).astype(np.uint8)
W = BG.ecc(BG.P1, V[0], room)
V = [BG.warp(f, W) for f in V]
CL = BG.CL
# his zone (941 px): torso + the right arm's whole path, below the neck; never her, never the stove/kadhai area
ZONE = BG.poly([[(120, 745), (300, 760), (420, 745), (560, 800), (640, 880), (640, 985), (120, 985)]]) > 0
NECK_Y = 760
face = BG.oval(BG.FACE_HIM, 0.42, 0.46)
def body(a):
    d = nd.gaussian_filter(np.abs(a - CL).max(2), 1.5) > 34
    m = d & ZONE & ~face
    m = nd.binary_opening(m, iterations=2); m = nd.binary_closing(m, iterations=4)
    lab, n = nd.label(m)
    if n:
        sz = nd.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))
    return nd.binary_fill_holes(m)
# colour match: video jacket -> P1 jacket (his torso patch, both still at frame 0)
J = BG.poly([[(200, 800), (420, 800), (420, 950), (200, 950)]]) > 0
J &= body(V[0]) & body(BG.P1)
mu_v, sd_v = V[0][J].mean(0), V[0][J].std(0) + 1e-3
mu_p, sd_p = BG.P1[J].mean(0), BG.P1[J].std(0)
match = lambda a: np.clip((a - mu_v) * (sd_p / sd_v) + mu_p, 0, 255)

def frame(f):
    G, _ = BG.frame(f)                       # the gif2 frame (faces, her, ladle, room)
    k = TL[min((f - BG.F0) // 2, len(TL) - 1)]
    Vf = match(V[k])
    mv = body(V[k])
    mg = body(G)                             # his body as the GIF frame draws it (to reveal where the video has room)
    reveal = mg & ~mv
    out = G.copy()
    rb = np.clip(nd.gaussian_filter(reveal.astype(np.float32), 1.2) * 1.3, 0, 1)[..., None]
    out = out * (1 - rb) + CL * rb
    # neck seam: feather 8 px across the neck line so the video collar meets P1's neck softly
    a = np.clip(nd.gaussian_filter(mv.astype(np.float32), 1.0) * 1.3, 0, 1)
    a *= np.clip((yy - NECK_Y + 8) / 16.0, 0, 1)
    a = a[..., None]
    return out * (1 - a) + Vf * a

if __name__ == "__main__":
    d = HERE / "frames24-B"; d.mkdir(exist_ok=True)
    for f in range(BG.F0, BG.F1):
        Image.fromarray(np.clip(frame(f), 0, 255).astype(np.uint8)).save(d / f"{f:04d}.png")
    print("B written")
