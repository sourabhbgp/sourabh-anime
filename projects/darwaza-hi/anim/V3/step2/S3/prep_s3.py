"""Scene 3a/3b + floor step 2 prep: register the edits on their keys (r/), masks (work/). Run: ../../../H/py prep_s3.py"""
import os, sys
os.environ.setdefault("U2NET_HOME", os.path.expanduser("~/.rembg"))
from pathlib import Path
import numpy as np, cv2
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "H"))
import seglib as L
F = L.FRAMES
SZ = L.PS


def fimg(n):
    return L.frame_img(n)


def save(a, n):
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(HERE / "r" / f"{n}.png")


def savem(m, n):
    Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8)).save(HERE / "work" / f"{n}.png")


_S = None
def rembg(a):
    global _S
    from rembg import remove, new_session
    if _S is None:
        _S = new_session("isnet-anime")
    return np.asarray(remove(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), session=_S))[..., 3].astype(np.float32) / 255


def diffm(a, b, thr=26, opn=3):
    d = (np.abs(a - b).max(2) > thr).astype(np.uint8)
    return cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((opn, opn), np.uint8)).astype(np.float32)


def fin(m, dil, sig, clear=None):
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)).astype(np.float32)
    m = cv2.dilate(m, np.ones((dil, dil), np.uint8))
    if clear is not None:
        m = m * clear
    return cv2.GaussianBlur(m, (0, 0), sig)


def box_only(box):
    m = np.zeros(SZ[::-1], np.float32); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = 1
    return m


EDITS = [("A2-ab", "S3-A2a", (200, 250, 941, 1000)), ("A2-bc1", "S3-A2b", (200, 250, 941, 1000)), ("A2-bc2", "S3-A2b", (200, 250, 941, 1000)),
         ("A3-m1", "S3-A3a", (250, 750, 941, 1450)), ("A3-m2", "S3-A3a", (250, 750, 941, 1450)), ("A3-door", "S3-A3b", (250, 400, 941, 1450)),
         ("S3-03-bc", "S3-03b", (150, 250, 941, 1250)), ("S3-04-wipe", "S3-04c", (0, 0, 941, 1000)), ("S3-04-mid", "S3-04a", (0, 300, 941, 1300)),
         ("S3-05-blink", "S3-05a", (400, 450, 650, 650)), ("S3-05-s1", "S3-05a", (250, 350, 941, 1150)), ("S3-05-s2", "S3-05a", (250, 350, 941, 1150)),
         ("S3-07-fing", "H-07", (500, 1180, 800, 1320))]
for e, base, box in EDITS:
    R, m = L.register_on(HERE / "e" / f"{e}.png", F / f"{base}.png", box)
    print(e, "on", base, "scale %.4f shift %.1f,%.1f" % m)
    save(R, e)
R_ = lambda n: L.img(HERE / "r" / f"{n}.png")

# S3-A1: the hand turning the roti (a vs b, inside her figure only)
a1, b1 = fimg("S3-A1a"), fimg("S3-A1b")
savem(fin(diffm(a1, b1, 22) * box_only((200, 600, 760, 1000)), 15, 4), "MA1")
# S3-A2: one figure mask, room = S3-A2a
U = np.zeros(SZ[::-1], np.float32)
for d in [fimg("S3-A2a"), fimg("S3-A2b"), fimg("S3-A2c"), R_("A2-ab"), R_("A2-bc1"), R_("A2-bc2")]:
    U = np.maximum(U, (rembg(d) > 0.3).astype(np.float32))
savem(fin(U, 31, 10), "MA2")
# S3-A3: box, foot and door (differences to S3-A3b), room = S3-A3b
b3 = fimg("S3-A3b"); U = np.zeros(SZ[::-1], np.float32)
for d in [fimg("S3-A3a"), R_("A3-m1"), R_("A3-m2"), R_("A3-door")]:
    U = np.maximum(U, diffm(d, b3, 22))
savem(fin(U, 21, 6), "MA3")
# S3-03: figure + phone, room = S3-03b
b03 = fimg("S3-03b"); U = np.zeros(SZ[::-1], np.float32)
for d in [fimg("S3-03a"), b03, R_("S3-03-bc"), fimg("S3-03c")]:
    U = np.maximum(U, (rembg(d) > 0.3).astype(np.float32))
    U = np.maximum(U, diffm(d, b03, 30) * box_only((0, 300, 941, 1350)))
savem(fin(U, 31, 10), "M03")
# S3-03 a->b: the face only (hope wakes)
savem(fin(diffm(fimg("S3-03a"), b03, 18) * box_only((380, 260, 760, 700)), 21, 8), "M03face")
# S3-04: the wipe (wipe vs c) and the plate (a, mid vs b)
c4 = fimg("S3-04c")
savem(fin(np.maximum(diffm(R_("S3-04-wipe"), c4, 22), 0), 31, 8), "M04wipe")
b4 = fimg("S3-04b"); U = np.maximum(diffm(fimg("S3-04a"), b4, 22), diffm(R_("S3-04-mid"), b4, 22))
savem(fin(U, 31, 8), "M04plate")
# S3-05: figure mask, the eyes for the blink
U = np.zeros(SZ[::-1], np.float32)
for d in [fimg("S3-05a"), fimg("H-01a"), R_("S3-05-s1"), R_("S3-05-s2")]:
    U = np.maximum(U, (rembg(d) > 0.3).astype(np.float32))
U[1180:] = 0
savem(fin(U, 31, 10), "M05")
savem(fin(diffm(R_("S3-05-blink"), fimg("S3-05a"), 18) * box_only((400, 450, 650, 650)), 11, 4), "M05eyes")
# S3-07: the strip (H-07 vs f, outside the hand) and the hand (H-07, fing, f, g)
h7, f7, g7 = fimg("H-07"), fimg("S3-07f"), fimg("S3-07g")
HAND = box_only((470, 1170, 830, 1320))
strip = diffm(h7, f7, 20) * box_only((560, 1150, 941, 1340)) * (1 - HAND)
savem(fin(strip, 15, 5), "M07strip")
U = np.zeros(SZ[::-1], np.float32)
for d in [f7, g7, R_("S3-07-fing")]:
    U = np.maximum(U, diffm(d, h7, 20) * HAND)
savem(fin(U, 21, 6), "M07hand")
print("done")
