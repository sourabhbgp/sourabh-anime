"""Fix 1 (Sourabh's note): shot 06 rebuilt with Maa's LEFT hand (far arm, mirrored hand for a facing touch).
Plate = plate-new.png (left hand cupping his right cheek, right arm down holding the pallu).
Reach drawings r-L1..r-L5 (Codex in-place edits of plate-new, only her left forearm and hand) are pasted with tight
arm-corridor mattes; her mouth and his eye patches (work-c/p06) are laid over every state.
Writes s3anim/shots/06/*.png and seq.json (old ones moved to fix1/lefthand/orig06/). Run gold06.py after this."""
import json
import shutil
import sys
from pathlib import Path
sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402
from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402
sys.path.insert(0, "projects/reel13-story-copy/s3anim/fix1/lefthand")
import handmask  # noqa: E402

PR = Path("projects/reel13-story-copy/s3anim")
F = PR / "fix1/lefthand"
P6 = PR / "work-c/p06"
SH = PR / "shots/06"
PLATE = F / "plate-new.png"
EYE = [235, 735, 325, 816]
# arm corridor: his cheek and ear below the eye box, the space between them, her waist side (no faces, no eye box)
ARMZ = [[200, 816, 385, 995], [200, 760, 235, 816], [325, 790, 400, 816], [300, 880, 665, 1180], [380, 1150, 645, 1425]]
CHEEKZ = [[200, 816, 332, 965], [200, 760, 235, 816]]
THUMBZ = [[200, 816, 385, 995], [200, 760, 235, 816], [325, 790, 400, 816]]


def rgba(p):
    return np.asarray(Image.open(p).convert("RGBA"), np.float32)


def over(base, layers):
    B = base.copy()
    for L in layers:
        a = L[..., 3:4] / 255
        B = B * (1 - a) + L[..., :3] * a
    return B


plate = np.asarray(Image.open(PLATE).convert("RGB"), np.float32)
H, W = plate.shape[:2]
# skin under his eye (inside the eye box bottom) and on his neck: the tone reference for face pastes
REF = np.zeros((H, W), bool)
REF[800:816, 250:320] = True
REF[970:995, 215:300] = True


def toned(src):
    """src drawing (registered at 0,0 by the reach jobs, err ~3) scaled per channel to the plate on his skin."""
    lum = plate @ np.array([0.299, 0.587, 0.114], np.float32)
    ok = REF & (lum > 95) & (plate[..., 0] - plate[..., 2] > 45)
    ok &= (src @ np.array([0.299, 0.587, 0.114], np.float32) > 95)
    g = np.median(plate[ok], 0) / np.maximum(np.median(src[ok], 0), 1)
    return np.clip(src * g, 0, 255)


def soft(zone, feather=4):
    m = comp.zone_mask(plate.shape, zone)
    m = ndi.binary_erosion(m, iterations=feather)
    return ndi.gaussian_filter(m.astype(np.float32), feather)[..., None]


def lay(base, src, a):
    return base * (1 - a) + src * a


FACE = soft(CHEEKZ)
CLEAN = toned(handmask.load(F / "r-L1.png"))        # his cheek and jaw with no hand: one source for L1 to L3
ARM = {"cheek": plate}
for k, src, zone in [("L1", "r-L1", ARMZ), ("L2", "r-L2", ARMZ), ("L3", "r-L3", ARMZ), ("L4", "r-L4", ARMZ),
                     ("L5", "r-L5", ARMZ), ("thumb", "r-thumb", THUMBZ)]:
    if not (F / f"{src}.png").exists():
        continue
    comp.patch(str(PLATE), str(F / f"{src}.png"), zone, str(F / f"p-{k}.png"), thr=18, grow=6)
    pk = rgba(F / f"p-{k}.png")
    img = over(plate, [pk])
    S = toned(handmask.load(F / f"{src}.png"))
    if k in ("L1", "L2", "L3"):       # hand not on his face: clean face, then this drawing's hand cut by its outline
        img = lay(img, CLEAN, FACE)
        hm = handmask.hand_mask(handmask.load(F / f"{src}.png"), pk[..., 3] / 255)
        img = lay(img, S, ndi.gaussian_filter(hm.astype(np.float32), 1)[..., None])
    else:                             # hand on his face: this drawing's own lower face, tone matched, soft edge
        img = lay(img, S, FACE)
    ARM[k] = img
MOUTH = {m: rgba(P6 / f"m-{m}.png") for m in ("slight", "aa", "ee", "o")}
CLOSED = rgba(P6 / "closed.png")
EYES = {"half": rgba(P6 / "bhalf.png"), "closed": rgba(P6 / "bclosed.png")}

# (time, layer, state, beat). Shot 19.05-21.5 (timing-s3.json). "Thank you, beta" 19.6-20.26, bangles 19.30.
EV = [(19.05, "arm", "L1", "her left hand appears low from behind her body"), (19.05, "mouth", "closed", ""),
      (19.05, "eye", "open", ""),
      (19.25, "arm", "L2", "hand rises, palm up (bangles 19.30)"),
      (19.45, "arm", "L3", "searching near his jaw, not touching"),
      (19.75, "arm", "L4", "fingertips find his jaw"),
      (19.877, "arm", "L5", "palm settling"),
      (20.01, "arm", "cheek", "cupped (06a hold)"),
      (19.543, "mouth", "slight", "Th-"), (19.643, "mouth", "aa", "-a(nk)"), (19.81, "mouth", "slight", "-nk"),
      (19.877, "mouth", "o", "you"), (20.01, "mouth", "ee", "be-"), (20.143, "mouth", "slight", "-t-"),
      (20.21, "mouth", "aa", "-ta"), (20.343, "mouth", "slight", "tail"),
      (20.443, "mouth", "closed", "warm closed smile, held"),
      (20.65, "arm", "thumb", "thumb strokes his cheek"), (20.917, "arm", "cheek", "thumb back"),
      (20.85, "eye", "half", "his eyes close into her hand"), (21.083, "eye", "closed", "closed to the cut")]
EV.sort(key=lambda e: e[0])
state, entries = {}, []
for t, layer, s, beat in EV:
    if layer == "arm" and s not in ARM:
        continue
    state[layer] = s
    key = (state.get("arm"), state.get("mouth"), state.get("eye"))
    if entries and abs(entries[-1][0] - t) < 1e-6:
        entries[-1] = (t, key, "; ".join(b for b in (entries[-1][2], beat) if b))
    else:
        entries.append((t, key, beat))

orig = F / "orig06"
if not orig.exists():
    orig.mkdir()
    for p in SH.glob("*"):
        shutil.copy2(p, orig / p.name)
for p in SH.glob("06-*.png"):
    p.unlink()
seq, made = [], set()
for t, (arm, mouth, eye), beat in entries:
    name = f"06-{arm}-{mouth}-{eye}.png"
    if name not in made:
        L = [CLOSED] + ([MOUTH[mouth]] if mouth != "closed" else []) + ([EYES[eye]] if eye != "open" else [])
        Image.fromarray(np.uint8(np.clip(over(ARM[arm], L) + 0.5, 0, 255))).save(SH / name)
        made.add(name)
    seq.append({"img": name, "from": t, "beat": beat})
json.dump(seq, open(SH / "seq.json", "w"), indent=1)
ts = [e["from"] for e in seq] + [21.5]
print("min hold frames", min(round((b - a) * 30) for a, b in zip(ts, ts[1:])))
for e in seq:
    print(e["from"], e["img"], e["beat"])
