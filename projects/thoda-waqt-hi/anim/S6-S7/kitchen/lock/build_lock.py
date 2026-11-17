"""S7-01 kitchen 9.0-12.6, LOCKED plate (worker klock, 2026-11-17).
P1 (frames/P1.png at 941 px) is the one plate. Every frame = P1's pixels, except inside ONE fixed soft mask (the union
of where his upper body / arms, her ladle arm + ladle, her head and the faces move). Inside it, per frame:
  - the old drawing's people (ib/frames24/NNNN.png: the kib drawings with their lip charts), each person moved by a
    per-drawing fit so the drawing's body lands on P1's locked lower body (him: fitted on his shorts + thighs; her:
    on her torso below the shoulders), feathered inside the jacket / at her shoulder;
  - where P1's own arms/head were and the drawing has none: lock/clean.png (Codex: P1 with the people removed),
    registered onto P1 and tone matched.
Below the lock lines (his hip, her shoulders), the counter, cabinets, stove, kadhai, floor, room: P1 only.
  PY lock/build_lock.py    -> lock/frames24/NNNN.png, lock/mask.png, lock/checks.json, lock/sheet-12fps.png
PY = cv venv (numpy scipy pillow opencv)."""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
KIT = HERE.parent
IBF = KIT / "ib" / "frames24"
CHART = json.loads((KIT / "ib" / "chart.json").read_text())["drawings"]
PW, PH = 941, 1672
F0, F1 = 216, 302

def load(p):
    return np.asarray(Image.open(p).convert("RGB").resize((PW, PH), Image.LANCZOS), np.float32)

P1 = load(KIT / "frames" / "P1.png")
gray = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY),
                                  (0, 0), 1.2).astype(np.float32)
yy, xx = np.mgrid[0:PH, 0:PW]

def box(x0, y0, x1, y1):
    m = np.zeros((PH, PW), np.uint8); m[y0:y1, x0:x1] = 255; return m

def ecc(ref, mov, msk, mode=cv2.MOTION_AFFINE):
    """warp W so that mov(W(x)) ~ ref(x) on msk."""
    W = np.eye(2, 3, dtype=np.float32)
    a, b = gray(ref), gray(mov)
    for lv in (4, 2, 1):
        S = np.array([[1 / lv, 0, 0], [0, 1 / lv, 0], [0, 0, 1]], np.float32)
        Wl = (S @ np.vstack([W, [0, 0, 1]]) @ np.linalg.inv(S))[:2].astype(np.float32)
        try:
            _, Wl = cv2.findTransformECC(cv2.resize(a, None, fx=1 / lv, fy=1 / lv), cv2.resize(b, None, fx=1 / lv, fy=1 / lv),
                                         Wl, mode, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7),
                                         cv2.resize(msk, None, fx=1 / lv, fy=1 / lv, interpolation=cv2.INTER_NEAREST), 3)
            W = (np.linalg.inv(S) @ np.vstack([Wl, [0, 0, 1]]) @ S)[:2].astype(np.float32)
        except cv2.error as e:
            print("ecc fail", lv, str(e)[:80])
    return W

def warp(a, W):
    return cv2.warpAffine(a, W, (PW, PH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)

# ---------------------------------------------------------------- clean plate onto P1 (room outside the people)
PEOPLE = np.zeros((PH, PW), bool)
PEOPLE[560:1460, 140:510] = True; PEOPLE[570:1470, 600:910] = True; PEOPLE[760:1010, 420:730] = True
CL = load(HERE / "clean.png")
Wc = ecc(P1, CL, ((~PEOPLE) * 255).astype(np.uint8), cv2.MOTION_HOMOGRAPHY if False else cv2.MOTION_AFFINE)
CL = warp(CL, Wc)
room = ~nd.binary_dilation(PEOPLE, iterations=10)
CL = np.clip((CL - CL[room].mean(0)) * (P1[room].std(0) / (CL[room].std(0) + 1e-3)) + P1[room].mean(0), 0, 255)
# local tone: low-frequency residual P1-CL from the room, spread under the people
res = (P1 - CL) * room[..., None]
wsum = nd.gaussian_filter(room.astype(np.float32), 40)[..., None] + 1e-3
CL = np.clip(CL + np.stack([nd.gaussian_filter(res[..., k], 40) for k in range(3)], -1) / wsum, 0, 255)

# ---------------------------------------------------------------- zones and lock lines (941 px)
HIP_Y0, HIP_Y1 = 905, 950          # his drawing fades out across this band (inside the jacket), P1 below
SH_X0, SH_X1 = 688, 702            # her arm: drawing left of the shoulder line, P1's body right of it
def ramp(v, a, b):                 # 1 at v<=a, 0 at v>=b
    return np.clip((b - v) / (b - a), 0, 1)
HIM_Z = np.zeros((PH, PW), np.float32); HIM_Z[540:1045, 120:660] = 1
HIM_Z *= ramp(yy, HIP_Y0, HIP_Y1) * 0 + 1   # (hip ramp applied to the drawing's alpha, not the zone)
HER_ARM_Z = np.zeros((PH, PW), np.float32); HER_ARM_Z[640:950, 300:740] = 1
HER_ARM_Z *= ramp(xx, SH_X0, SH_X1)
HER_HEAD = np.clip((1.0 - np.hypot((xx - 760) / 105.0, (yy - 690) / 120.0)) / 0.12, 0, 1) * ramp(yy, 770, 800)
COUNTER_FRONT = 1040               # front edge of the counter top: never changed
KADHAI = np.zeros((PH, PW), bool); KADHAI[835:975, 400:655] = True

def seg(D, zone, thr=26):
    """people pixels of drawing D (on P1's camera) inside zone: where D differs from the clean room."""
    d = nd.gaussian_filter(np.abs(D - CL).max(2), 1.5)
    m = (d > thr) & (zone > 0)
    m = nd.binary_opening(m, iterations=2)
    m = nd.binary_closing(m, iterations=5)
    m = nd.binary_fill_holes(m)
    lab, n = nd.label(m)
    if n:
        s = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, v in enumerate(s) if v > 1500])
    return m

# ---------------------------------------------------------------- per-drawing body fits
def drawing_of(f):
    return max((d for d in CHART if d["frame24"] <= f), key=lambda d: d["frame24"])["drawing"]
FITS = {}
def fits(name, D):
    if name not in FITS:
        if name == "P1":
            FITS[name] = (np.eye(2, 3, dtype=np.float32), np.eye(2, 3, dtype=np.float32))
        else:
            Wh = ecc(P1, D, box(150, 935, 500, 1180), cv2.MOTION_TRANSLATION)          # his shorts + thighs (the locked lower body)
            Wm = ecc(P1, D, box(690, 790, 900, 1150), cv2.MOTION_TRANSLATION)          # her torso below the shoulders
            FITS[name] = (Wh, Wm)
            print(name, "him", np.round(Wh, 3).tolist(), "her", np.round(Wm, 3).tolist())
    return FITS[name]

def skin(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (r > 150) & (r - g > 45) & (b > 90)
def steel(a):
    return (a.max(2) - a.min(2) < 40) & (a.mean(2) > 110)
P1HIM = seg(P1, HIM_Z)
P1HER = seg(P1, HER_ARM_Z)

def frame(f):
    D = load(IBF / f"{f:04d}.png")
    name = drawing_of(f)
    Wh, Wm = fits(name, D)
    Dh, Dm = warp(D, Wh), warp(D, Wm)
    # the drawing's people, moved onto P1's bodies
    sh = seg(Dh, HIM_Z) & (yy < COUNTER_FRONT)
    sh &= ~KADHAI | skin(Dh)                         # the kadhai stays P1's: only his hand over it
    # his drawing fades into P1's jacket across the hip band where P1 has him; where P1 is room (he leans past
    # P1's outline) the drawing stays solid down to the counter top surface
    ah = sh * np.where(P1HIM, ramp(yy, HIP_Y0, HIP_Y1), (yy < 1000).astype(np.float32))
    # below the hip band only a hand resting on the counter top beside his thigh (x > 395)
    hand = sh & (yy >= HIP_Y1) & (xx > 395) & (np.abs(Dh - P1).max(2) > 40)
    ah = np.maximum(ah, hand)
    smm = seg(Dm, HER_ARM_Z) & (~KADHAI | skin(Dm) | steel(Dm))
    am = np.maximum(smm * HER_ARM_Z, HER_HEAD)
    # P1's own people in the same zones (to be replaced by the clean room where the drawing has nothing)
    p1h = P1HIM & (yy < HIP_Y0)
    p1m = P1HER & (xx < SH_X1)
    soft = lambda m, s=1.6: np.clip(nd.gaussian_filter(m.astype(np.float32), s) * 1.15, 0, 1)
    ah, am = soft(ah), soft(am)
    hole = soft(nd.binary_dilation(p1h | p1m, iterations=4) & ~KADHAI | (nd.binary_dilation(p1m, iterations=4) & KADHAI), 2.0)
    out = P1 * (1 - hole[..., None]) + CL * hole[..., None]
    out = out * (1 - am[..., None]) + Dm * am[..., None]
    out = out * (1 - ah[..., None]) + Dh * ah[..., None]
    return out, name

if __name__ == "__main__":
    od = HERE / "frames24"; od.mkdir(exist_ok=True)
    outs = {}
    for f in range(F0, F1):
        outs[f], _ = frame(f)
    # ONE fixed soft mask = union of every frame's change, softened; then every frame is re-composed through it
    ch = np.zeros((PH, PW), bool)
    for f, o in outs.items():
        ch |= np.abs(o - P1).max(2) > 0.5
    M = np.clip(nd.gaussian_filter(nd.binary_dilation(ch, iterations=3).astype(np.float32), 2) * 1.5, 0, 1)
    M[ch] = 1
    Image.fromarray((M * 255).astype(np.uint8)).save(HERE / "mask.png")
    worst = 0.0
    for f, o in outs.items():
        o = P1 * (1 - M[..., None]) + o * M[..., None]
        o8 = np.clip(o + 0.5, 0, 255).astype(np.uint8)
        Image.fromarray(o8).save(od / f"{f:04d}.png")
        P18 = np.clip(P1 + 0.5, 0, 255).astype(np.uint8)
        worst = max(worst, float(np.abs(o8.astype(int) - P18.astype(int))[M == 0].max()))
        outs[f] = o8
    chk = dict(frames=len(outs), mask_px=int((M > 0).sum()), max_diff_outside_mask=worst,
               fits={k: [np.round(v[0], 3).tolist(), np.round(v[1], 3).tolist()] for k, v in FITS.items()})
    (HERE / "checks.json").write_text(json.dumps(chk, indent=1))
    print(json.dumps(chk))
    tiles = []
    for f in range(F0, F1, 2):
        im = Image.fromarray(outs[f]).resize((282, 501), Image.LANCZOS)
        ImageDraw.Draw(im).text((4, 4), f"{f / 24:.2f} {drawing_of(f)}", fill=(255, 30, 30)); tiles.append(im)
    cols = 11; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (282 * cols, 501 * rows))
    for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * 282, (i // cols) * 501))
    sh.save(HERE / "sheet-12fps.png")
