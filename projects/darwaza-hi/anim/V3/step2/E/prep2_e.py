"""Register each Codex edit (and the board's own pose frames) on its shot's key plate and cut its difference matte.
Writes work/r-<name>.png (registered) and work/m-<name>.png (matte), plus work/masks.png (a check sheet).
Run: ../../../H/py prep2_e.py [names...]"""
import sys
import numpy as np
from PIL import Image
import elib as E

ED = E.HERE / "edits"
W = E.WORK
# name: (source, key, changed zone = ORB exclusion and matte zone, matte options)
JOBS = {
    # E1-03: her hand lifting (key E1-03b); the blink (eyes only, mouth excluded: the mouth is lip-synced)
    "e13-h1": (ED / "e13-h1.png", "E1-03b", (150, 960, 941, 1500), dict(thr=22, close=41, grow=8, feather=4, keep_largest=1)),
    "e13-h2": (ED / "e13-h2.png", "E1-03b", (150, 960, 941, 1500), dict(thr=22, close=41, grow=8, feather=4, keep_largest=1)),
    "e13-h3": (ED / "e13-h3.png", "E1-03b", (150, 960, 941, 1500), dict(thr=22, close=41, grow=8, feather=4, keep_largest=1)),
    "E1-03c": (E.FR / "E1-03c.png", "E1-03b", (150, 960, 941, 1500), dict(thr=22, close=41, grow=8, feather=4, keep_largest=1)),
    "e13-blink": (ED / "e13-blink.png", "E1-03b", (300, 590, 640, 830), dict(thr=18, grow=7, feather=4)),
    # E3-01: the palm down the sleeve (key E3-01a)
    "e31-s1": (ED / "e31-s1.png", "E3-01a", (0, 0, 941, 1120), dict(thr=24, coarse=4, close=31, grow=12, feather=5, keep_largest=3)),
    "e31-s2": (ED / "e31-s2.png", "E3-01a", (0, 0, 941, 1120), dict(thr=24, coarse=4, close=31, grow=12, feather=5, keep_largest=3)),
    "e31-s3": (ED / "e31-s3.png", "E3-01a", (0, 0, 941, 1120), dict(thr=24, coarse=4, close=31, grow=12, feather=5, keep_largest=3)),
    # E3-02: the hands (key E3-02b, her face stays b's and is lip-synced)
    "E3-02a": (E.FR / "E3-02a.png", "E3-02b", (0, 950, 941, 1420), dict(thr=20, close=31, grow=8, feather=4, keep_largest=2)),
    "e32-p1": (ED / "e32-p1.png", "E3-02b", (0, 950, 941, 1420), dict(thr=20, close=31, grow=8, feather=4, keep_largest=2)),
    "e32-p2": (ED / "e32-p2.png", "E3-02b", (0, 950, 941, 1420), dict(thr=20, close=31, grow=8, feather=4, keep_largest=2)),
    "E3-02c": (E.FR / "E3-02c.png", "E3-02b", (0, 950, 941, 1420), dict(thr=20, close=31, grow=8, feather=4, keep_largest=2)),
    # E3-03 b layer: the plate push (key E3-03b); c layer: her arm before and during the reach (key E3-03c2, whose
    # face is lip-synced; the zone keeps her face out)
    "e33-q1": (ED / "e33-q1.png", "E3-03b", (0, 740, 720, 1460), dict(thr=22, close=31, grow=8, feather=4, keep_largest=1)),
    "e33-q2": (ED / "e33-q2.png", "E3-03b", (0, 740, 720, 1460), dict(thr=22, close=31, grow=8, feather=4, keep_largest=1)),
    "E3-03b2": (E.FR / "E3-03b2.png", "E3-03b", (0, 740, 720, 1460), dict(thr=22, close=31, grow=8, feather=4, keep_largest=1)),
    "E3-03c": (E.FR / "E3-03c.png", "E3-03c2", (60, 640, 560, 1000), dict(thr=22, close=21, grow=6, feather=3, keep_largest=1)),
    "e33-r1": ("CROP:e33-r1", "E3-03c2", (60, 640, 560, 1000), dict(thr=22, close=21, grow=6, feather=3, keep_largest=1)),
}


def source(src):
    """A crop edit (E3-03c's reach, drawn on the 2x crop) put back into the full E3-03c frame."""
    if isinstance(src, str) and src.startswith("CROP:"):
        from prep_e import C3C
        x0, y0, x1, y1 = C3C
        full = E.frame("E3-03c").copy()
        ed = np.asarray(Image.open(ED / f"{src[5:]}.png").convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32)
        full[y0:y1, x0:x1] = ed
        return full
    return E.rgb(src)

# one shared matte for a group (the union of its members, closed and grown): every drawing of the move is pasted in
# the same region, so no drawing's arm is cut by its own matte (E3-01: a's arm and the edit's sleeve mixed)
GROUPS = {"e31": ["e31-s1", "e31-s2", "e31-s3"]}

if __name__ == "__main__":
    import cv2
    names = sys.argv[1:] or list(JOBS)
    tiles = []
    done = {}
    for n in names:
        src, key, zone, opt = JOBS[n]
        K = E.frame(key)
        print(n, "on", key)
        R = E.register(source(src), K, zone)
        _, m = E.lowfix(R, K, zone, **opt)
        done[n] = (R, m, K, zone, opt)
    for g, mem in GROUPS.items():
        if all(x in done for x in mem):
            u = np.max([done[x][1] for x in mem], axis=0)
            u = (u > 0.3).astype(np.uint8)
            u = cv2.morphologyEx(u, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
            u = cv2.dilate(u, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))).astype(np.float32)
            u = cv2.GaussianBlur(u, (0, 0), 6)
            for x in mem:
                done[x] = done[x][:1] + (u,) + done[x][2:]
    for n, (R, m, K, zone, opt) in done.items():
        sig = opt.get("sigma", 24)
        G = lambda a: cv2.GaussianBlur(a, (0, 0), sig)
        w = 1 - np.clip(cv2.dilate(m, np.ones((31, 31), np.uint8)), 0, 1)
        R = R + G((K - R) * w[..., None]) / (G(w)[..., None] + 1e-4)
        E.save(R, W / f"r-{n}.png")
        E.save_mask(m, W / f"m-{n}.png")
        vis = E.comp(K * 0.45, R, m)
        tiles.append(Image.fromarray(np.clip(vis, 0, 255).astype(np.uint8)).resize((235, 418)))
    sheet = Image.new("RGB", (235 * len(tiles), 418))
    for i, t in enumerate(tiles):
        sheet.paste(t, (235 * i, 0))
    sheet.save(W / "masks.png")
