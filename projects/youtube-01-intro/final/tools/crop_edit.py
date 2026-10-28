"""Redraw one area of a graded frame with the local klein edit model and put it back feathered (2026-10-28 opening fixes).
The crop is scaled so its long side is 1024 (4x the pixels for small things), edited with "Keep image 1 exactly ... change
only ...", scaled back and composited by one of two rules:
  grey  (frozen props: spoon, pot, burner, a frozen person, a background): the new patch goes neutral grey, level-matched to
        the old crop's grey mean; the hero's pixels (old hero mask) stay exactly as they were.
  hero  (his poses: stride, flip-flop, hand, blink): coloured skin/navy/mustard/black-hair pixels of the new patch are kept in
        colour; where old and new are both grey the OLD pixel stays (the background never jitters between pose frames);
        where the new is grey but the old was his colour (a limb moved away) the new pixel is used, neutralised.
--protect x0,y0,x1,y1 (repeatable) restores the original pixels there (his face, her face). Prints the max change outside
the edit box and inside the protected boxes (both must be 0).
Usage: crop_edit.py <in> <out> x0,y0,x1,y1 "<prompt>" [--mode grey|hero] [--ref img ...] [--lora] [--seed N]
       [--protect x0,y0,x1,y1 ...] [--feather F] [--keepraw]"""
import argparse, re, subprocess, sys, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = Path("/Users/sourabh/Desktop/sourabh-anime")
LORA = ROOT / "lab/lead-phase2/klein-v3-out/klein-v3/leadboy_klein-v3/leadboy_klein-v3.safetensors"
KLEIN = ["mflux-generate-flux2-edit", "--model", "mflux-community/flux2-klein-4b-mflux-q8", "--base-model", "flux2-klein-4b",
         "--low-ram", "--steps", "4"]
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("box"); ap.add_argument("prompt")
ap.add_argument("--mode", default="grey"); ap.add_argument("--ref", nargs="*", default=[])
ap.add_argument("--lora", action="store_true"); ap.add_argument("--seed", default="5")
ap.add_argument("--protect", action="append", default=[]); ap.add_argument("--protect-soft", action="append", default=[]); ap.add_argument("--feather", type=int, default=0)
ap.add_argument("--keepraw", action="store_true"); ap.add_argument("--long", type=int, default=1024); ap.add_argument("--nokeep", action="store_true")
a = ap.parse_args()
x0, y0, x1, y1 = map(int, a.box.split(","))
im = Image.open(a.src).convert("RGB")
W, H = im.size
crop = im.crop((x0, y0, x1, y1))
cw, ch = crop.size
k = a.long / max(cw, ch)
mw, mh = max(256, round(cw * k / 16) * 16), max(256, round(ch * k / 16) * 16)
out = Path(a.out)
tmp = out.with_name(out.stem + "-ce-in.png"); crop.resize((mw, mh), Image.LANCZOS).save(tmp)
raw = out.with_name(out.stem + "-ce-raw.png"); raw.unlink(missing_ok=True)
while subprocess.run(["pgrep", "-f", "mflux-generate"], capture_output=True).stdout.strip():
    print("wait: another mflux job", flush=True); time.sleep(15)
while True:
    free = int(re.search(r"(\d+)%", subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.splitlines()[-1]).group(1))
    if free >= 35:
        break
    print("wait mem", free, flush=True); time.sleep(20)
extra = (["--lora-paths", str(LORA), "--lora-scales", "1.0"] if a.lora else []) + (["--vae-tiling", "--vae-tile-size", "1024"] if max(mw, mh) > 1400 else [])
r = subprocess.run(KLEIN + extra + ["--image-paths", str(tmp), *a.ref, "--prompt", ("leadboy. " if a.lora else "") + a.prompt +
                   " Crisp clean line art, cel shading, no text.", "--width", str(mw), "--height", str(mh), "--seed", a.seed,
                   "--output", str(raw)], capture_output=True, text=True)
if r.returncode:
    sys.exit("FAILED " + r.stderr[-400:])
new = np.asarray(Image.open(raw).convert("RGB").resize((cw, ch), Image.LANCZOS)).astype(float)
old = np.asarray(crop).astype(float)
lum = lambda x: (x[..., 0] * 0.3 + x[..., 1] * 0.59 + x[..., 2] * 0.11)[..., None]
sat = lambda x: (x.max(-1) - x.min(-1))
def herocol(x):  # his colours: skin, navy, mustard (black hair is grey-ish, handled by old mask)
    hsv = np.asarray(Image.fromarray(x.astype(np.uint8)).convert("HSV")).astype(float) / 255
    return (hsv[..., 1] > 0.18) & (sat(x) > 22)
oldc, newc = herocol(old), herocol(new)
greyfrozen = lambda x, ref: np.repeat(lum(x), 3, -1) * (lum(ref)[..., 0].mean() / max(lum(x)[..., 0].mean(), 1))
if a.mode == "grey":
    g = np.clip(greyfrozen(new, old), 0, 255)
    keep_old = ndimage.binary_dilation(oldc, iterations=2)  # his pixels stay as drawn
    unchanged = np.abs(lum(g)[..., 0] - lum(old)[..., 0]) < 14  # same picture there: old pixel (no tone patches)
    unchanged = ndimage.binary_opening(unchanged, iterations=2) & (not a.nokeep)
    res = np.where((keep_old | unchanged)[..., None], old, g)
else:
    newg = np.repeat(lum(new), 3, -1)
    # grey world pixels of the new patch: matched to the old grey level
    gm = ~oldc & ~newc
    scale = lum(old)[..., 0][gm].mean() / max(lum(new)[..., 0][gm].mean(), 1) if gm.any() else 1.0
    res = np.where(newc[..., None], new, np.clip(newg * scale, 0, 255))
    both_grey = ~oldc & ~newc
    # keep the old background where the new one is essentially the same picture (no jitter); redraws where it changed a lot
    same = np.abs(lum(new)[..., 0] * scale - lum(old)[..., 0]) < 40
    near_hero = ndimage.binary_dilation(oldc | newc, iterations=25)
    res = res if a.nokeep else np.where((both_grey & (same | ~near_hero))[..., None], old, res)
m = Image.new("L", (cw, ch), 0); f = a.feather or max(8, min(cw, ch) // 12)
ImageDraw.Draw(m).rectangle((f, f, cw - f, ch - f), fill=255); m = np.asarray(m.filter(ImageFilter.GaussianBlur(f / 2))).astype(float)[..., None] / 255
# box edges that touch the frame edge need no feather
if x0 == 0: m[:, :f] = m[:, f:f + 1]
if y0 == 0: m[:f] = m[f:f + 1]
if x1 == W: m[:, -f:] = m[:, -f - 1:-f]
if y1 == H: m[-f:] = m[-f - 1:-f]
comp = old * (1 - m) + res * m
full = np.asarray(im).astype(float).copy()
full[y0:y1, x0:x1] = comp
orig = np.asarray(im).astype(float)
for p in a.protect:
    px0, py0, px1, py1 = map(int, p.split(","))
    full[py0:py1, px0:px1] = orig[py0:py1, px0:px1]
for p in a.protect_soft:  # feathered: exact inside, blends out over 24 px around it
    px0, py0, px1, py1 = map(int, p.split(","))
    pm = np.zeros(full.shape[:2]); pm[py0:py1, px0:px1] = 1
    pm = np.maximum(pm, ndimage.gaussian_filter(ndimage.binary_dilation(pm > 0, iterations=24).astype(float), 8))[..., None]
    full = full * (1 - pm) + orig * pm
Image.fromarray(np.clip(full, 0, 255).round().astype(np.uint8)).save(out)
d = np.abs(full - orig).max(-1)
outside = d.copy(); outside[y0:y1, x0:x1] = 0
print(out, "max change outside box", outside.max(), "| protect max",
      max([d[int(p.split(',')[1]):int(p.split(',')[3]), int(p.split(',')[0]):int(p.split(',')[2])].max() for p in a.protect] or [0]))
if not a.keepraw:
    raw.unlink(); tmp.unlink()
