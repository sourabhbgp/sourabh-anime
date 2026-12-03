"""Codex sometimes returns an in-place edit zoomed out (about 0.85) and shifted. comp.register only searches
0.97-1.03, so this pre-registers a whole-frame edit to the plate with a wide search (scale 0.78-1.10, shift +-160 px)
on everything outside the arm zone, and writes <name>-reg.png in plate space. Prints the error (mean abs grey diff).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s3anim/touchb/reg.py raw/L1.png ..."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, "projects/reel13-story-copy/s1anim/tools-b")
import comp  # noqa: E402

TB = Path("projects/reel13-story-copy/s3anim/touchb")
P = np.asarray(Image.open(TB / "plate.png").convert("RGB"), np.float32)
H, W = P.shape[:2]
ARMZ = [[150, 760, 380, 1000], [280, 900, 820, 1600]]


def search(Pg, Ei, keep, k, scales, dxs, dys):
    w, h = W // k, H // k
    Ps = np.asarray(Image.fromarray(np.uint8(Pg)).resize((w, h), Image.BILINEAR), np.float32)
    Es = Ei.convert("L").resize((w, h), Image.BILINEAR)
    kp = np.asarray(Image.fromarray(keep).resize((w, h), Image.NEAREST))
    best = None
    for s in scales:
        for dx in dxs:
            for dy in dys:
                e = np.asarray(comp.warp(Es, s, dx / k, dy / k, (w, h)), np.float32)
                ok = kp & (e > 0)
                err = float(np.mean(np.abs(e - Ps)[ok]))
                if best is None or err < best[0]:
                    best = (err, s, dx, dy)
    return best


def register(path):
    Ei = Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)
    Z = comp.zone_mask(P.shape, ARMZ)
    keep = ~ndi.binary_dilation(Z, iterations=10)
    keep[:40] = keep[-40:] = False
    keep[:, :40] = keep[:, -40:] = False
    Pg = comp.gray(P)
    b = search(Pg, Ei, keep, 8, np.arange(0.78, 1.101, 0.02), range(-160, 161, 16), range(-160, 161, 16))
    _, s, dx, dy = b
    b = search(Pg, Ei, keep, 4, np.arange(s - 0.02, s + 0.021, 0.005), np.arange(dx - 16, dx + 17, 4),
               np.arange(dy - 16, dy + 17, 4))
    _, s, dx, dy = b
    b = search(Pg, Ei, keep, 2, np.arange(s - 0.005, s + 0.0051, 0.001), np.arange(dx - 4, dx + 4.1, 1),
               np.arange(dy - 4, dy + 4.1, 1))
    err, s, dx, dy = b
    out = Path(path).with_name(Path(path).stem + "-reg.png")
    comp.warp(Ei, s, dx, dy, (W, H)).save(out)
    print(f"{path}: err {err:.2f} s {s:.3f} d ({dx:+.0f},{dy:+.0f}) -> {out}")
    return err


if __name__ == "__main__":
    for p in sys.argv[1:]:
        register(p if "/" in p and Path(p).exists() else TB / p)
