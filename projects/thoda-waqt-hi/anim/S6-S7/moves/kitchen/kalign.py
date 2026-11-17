"""kalign: S7-01 kitchen 9.0-12.6 by the Scene 3 handover method on REGISTERED plates (Sourabh 2026-11-17 21:xx).
P1 hold ("Dho liye!" mouths) > reach clip (P1 > P2-reg) > P2 hold > bite clip (P2-reg > P3-reg) > P3 hold ("Chal hat!").
Inside ONE fixed soft mask per move (union of where the clip moves + where the end plates differ, in the crop of
in/crops-aligned.json) the model's drawing, colour gain/offset + low-frequency residual so the ends land on the
plates; outside it the start plate's own pixels for the whole move (her face never generated: an ellipse is cut out
of the mask), the end plate from the hold after. No face paste, no room swap, no crop seam (mask fades inside crop).
  python kalign.py raw/<reach>.mp4 raw/<bite>.mp4 [--export]        (scratchpad cv venv: numpy scipy pillow opencv)"""
import json, os, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage as nd
os.environ["KALIGN"] = "1"
HERE = Path(__file__).resolve().parent; MV = HERE.parent
sys.path.insert(0, str(MV)); sys.path.insert(0, str(HERE))
ARGS = sys.argv[1:]; sys.argv = [sys.argv[0]]
import composite as C
import kcomp as KC
C.read_clip = KC._read                          # no camera lerp: the clips are on P1's camera already
PW, PH, FPS = C.PW, C.PH, 24
S = PW / 1080
KA = json.loads((HERE / "in" / "crops-aligned.json").read_text())
CROP = tuple(int(round(v * S)) for v in KA["crop"])
REG = json.loads((HERE / "work" / "reg.json").read_text())
KF = MV.parent / "kitchen" / "frames"
Sm = np.diag([S, S, 1.0])
HM = {"P1": np.eye(3), **{k: Sm @ np.array(v["H"]) @ np.linalg.inv(Sm) for k, v in REG.items()}}   # P1 px -> plate px
LAMP = None
def lamp_alpha():
    global LAMP
    if LAMP is None:
        # P1's own ceiling + lamp band (above the heads and the crop) and floor band (below the feet): the redrawn
        # plates differ there only in texture (lamp glow, tiles, reflections), which flickered at the hold cuts
        m = np.zeros((PH, PW), np.float32); m[0:int(330 * S), int(380 * S):int(720 * S)] = 1
        m[:int(455 * S)] = 1; m[int(1745 * S):] = 1
        LAMP = np.clip(nd.gaussian_filter(m, 18 * S) * 1.05, 0, 1)[..., None]
    return LAMP
_cache = {}
def regm(name, t):
    """the plate `name` (P1/P2/P3) with its lip-chart mouth at time t, on P1's camera (941 px)."""
    key = (name, tuple(ch(t) for _, ch in KC.CHART.get(name, [])))
    if key not in _cache:
        P = KC.with_mouths(name, t)
        if name != "P1":
            P = cv2.warpPerspective(P.astype(np.float32), HM[name], (PW, PH), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                                    borderMode=cv2.BORDER_REPLICATE)   # thin edge wedge: replicate (P1 there doubled the fridge)
            P1 = KC.plate("P1")
            a = lamp_alpha(); P = P1 * a + P * (1 - a)
        _cache[key] = P
    return _cache[key]
NAMEMAP = {"P1": "P1", "P2-reg": "P2", "P3-reg": "P3"}
C.plate = lambda n: regm(NAMEMAP[n], -9.0)      # plain plates (no chart mouth) for the colour fit
def face_c(face):
    pl, x, y, s = KC.FB[face]
    p = np.linalg.inv(HM[pl]) @ np.array([(x + s / 2) * S, (y + s / 2) * S, 1.0])
    return p[0] / p[2], p[1] / p[2], s * S
TM = {"reach": dict(t0=10.25, t1=10.917, pick="range:0:40:5"),   # on twos; tap lands with the ladle sound 10.9
      "bite": dict(t0=11.042, t1=11.708, pick="range:0:40:5")}   # potato at his lips on the bite sound 11.7
for mv, (a, b) in KA["moves"].items():
    C.CROPS[mv] = dict(first=a, last=b, crop=CROP, size=KA["size"], frames=41)
    C.TIMING[mv] = TM[mv]

SHOULDER = 800   # her right shoulder line, 1080 px
def build(move, clip):
    M = C.Move(move, clip)
    X0, Y0, X1, Y1 = CROP
    # her face is never generated: cut her head ellipse (start + end plate places) out of the mask
    yy, xx = np.mgrid[Y0:Y1, X0:X1]
    keep = np.ones((Y1 - Y0, X1 - X0), np.float32)
    for f in ("mum" + NAMEMAP[M.Aname], "mum" + NAMEMAP[M.Bname]):
        cx, cy, s = face_c(f)
        r = np.hypot((xx - cx) / (0.72 * s), (yy - cy + 0.12 * s) / (0.80 * s))   # her whole head + hair
        keep = np.minimum(keep, np.clip((r - 1.0) / 0.25, 0, 1))
    # her torso and saree stay the plate's (the model sways them: a ghost blouse/braid at the mask edge); only her ladle
    # arm, left of her shoulder line, is the model's
    xs = np.arange(X0, X1)
    keep = np.minimum(keep, np.clip((SHOULDER * S - xs) / (15 * S), 0, 1)[None, :] * np.ones((Y1 - Y0, 1)))
    M.alpha = M.alpha * np.clip(keep, 0, 1)
    n = len(M.draw)
    f0, f1 = round(M.tm["t0"] * FPS), round(M.tm["t1"] * FPS)
    M.frames24 = [round(f0 + (f1 - f0) * j / (n - 1)) for j in range(n)]
    return M

def frame_at(f, R, B):
    t = f / FPS
    for M in (R, B):
        if M.frames24[0] <= f < M.frames24[-1]:
            j = max(i for i, fj in enumerate(M.frames24) if fj <= f)
            if j == 0: break
            A = NAMEMAP[M.Aname]
            out = regm(A, t).copy()
            X0, Y0, X1, Y1 = CROP
            a3 = M.alpha[..., None]
            out[Y0:Y1, X0:X1] = out[Y0:Y1, X0:X1] * (1 - a3) + M.draw[j] * a3
            return out, f"{M.move}-{j}"
    name = "P1" if f < R.frames24[-1] else "P2" if f < B.frames24[-1] else "P3"
    return regm(name, t), name

if __name__ == "__main__":
    R = build("reach", MV / ARGS[0]); B = build("bite", MV / ARGS[1])
    tag = Path(ARGS[0]).stem.split("-s")[-1] + "_" + Path(ARGS[1]).stem.split("-s")[-1]
    W = HERE / "work"
    for M in (R, B):
        Image.fromarray((M.alpha * 255).astype(np.uint8)).save(W / f"kal-{M.move}-mask.png")
    f0, f1 = int(round(KC.T_IN * FPS)), int(round(KC.T_OUT * FPS))
    seq, last = [], None
    for f in range(f0, f1):
        P, lab = frame_at(f, R, B)
        key = (lab, tuple(ch(f / FPS) for chs in KC.CHART.values() for _, ch in chs))
        seq.append((f, P, lab, key != last)); last = key
    # checks: outside the masks every frame = a plate exactly; the room never moves (vs P1 outside the people)
    info = {m.move: dict(times=[round(x / FPS, 3) for x in m.frames24], idx=m.idx, gain=[round(g, 3) for g in m.gain],
                         err_first=round(m.err0, 2), err_last=round(m.err1, 2)) for m in (R, B)}
    (W / f"kal-{tag}-checks.json").write_text(json.dumps(info, indent=1, default=float))
    # 12 fps sheet, full frame
    tiles = []
    for f, P, lab, _ in seq[::2]:
        im = Image.fromarray(np.clip(P + .5, 0, 255).astype(np.uint8)).resize((300, 533), Image.LANCZOS)
        ImageDraw.Draw(im).text((4, 4), f"{f / FPS:.2f} {lab}", fill=(255, 30, 30)); tiles.append(im)
    cols = 11; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (300 * cols, 533 * rows))
    for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * 300, (i // cols) * 533))
    sh.save(W / f"kal-{tag}-sheet.png")
    # crop-zoom sheet of the moves only (hands)
    X0, Y0, X1, Y1 = CROP
    tiles = []
    for f, P, lab, new in seq:
        if new and "-" in lab:
            im = Image.fromarray(np.clip(P[Y0:Y1, X0:X1] + .5, 0, 255).astype(np.uint8)).resize((470, 400), Image.LANCZOS)
            ImageDraw.Draw(im).text((4, 4), f"{f / FPS:.3f} {lab}", fill=(255, 30, 30)); tiles.append(im)
    cols = 6; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (470 * cols, 400 * rows))
    for i, im in enumerate(tiles): sh.paste(im, ((i % cols) * 470, (i // cols) * 400))
    sh.save(W / f"kal-{tag}-hands.png")
    if "--export" in ARGS:
        d = HERE / "frames"; d.mkdir(exist_ok=True)
        for p in d.glob("*.png"): p.unlink()
        chart, k = [], 0
        for f, P, lab, new in seq:
            if not new: continue
            fn = f"kitchen-{k:02d}.png"; k += 1
            Image.fromarray(np.clip(P + .5, 0, 255).astype(np.uint8)).save(d / fn)
            chart.append({"frame24": f, "time": round(f / FPS, 4), "plate": fn, "what": lab})
        (d / "chart.json").write_text(json.dumps({"move": "kitchen", "method": "kalign (registered plates, handover mask)",
                                                 "clips": ARGS[:2], "window": [KC.T_IN, KC.T_OUT], "drawings": chart}, indent=1))
        print(k, "drawings exported")
    print(json.dumps(info, default=float))
