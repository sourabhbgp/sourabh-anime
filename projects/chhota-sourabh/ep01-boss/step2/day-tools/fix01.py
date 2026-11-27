#!/usr/bin/env python3
"""Fix 2 for shot 01: hand drawings keep the plate's hair outside the hand.
Each drawing = plate; inside the base hand's footprint one shared revealed fill (lift raw, else up raw);
inside the drawing's own hand polygon its own raw hand. Polygons traced on grids (board px)."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import sys
EP = sys.argv[1]; S = sys.argv[2]
plate = np.asarray(Image.open(f"{EP}/board/frames/S1-01.png").convert("RGB")).astype(np.float32)
up = np.asarray(Image.open(f"{S}/a01-up-rgb.png").convert("RGB")).astype(np.float32)
lift = np.asarray(Image.open(f"{S}/a01-lift-rgb.png").convert("RGB")).astype(np.float32)
H, W = plate.shape[:2]
P = {
 "base": [(116,709),(171,636),(244,586),(353,573),(389,571),(462,600),(589,623),(589,586),(698,586),(716,591),(807,555),(941,509),
          (941,748),(807,760),(716,772),(707,780),(650,787),(600,783),(557,769),(500,744),(450,735),(400,730),(350,737),(300,762),(264,780),(229,780),(200,762),(180,744),(150,737),(129,721)],
 "up": [(151,630),(180,589),(262,539),(371,536),(407,548),(507,616),(585,630),(598,580),(698,585),(807,539),(941,494),
        (941,716),(807,744),(716,771),(707,775),(653,780),(589,771),(489,753),(416,735),(389,716),(334,707),(262,712),(230,707),(171,675),(153,644)],
 "lift": [(125,667),(171,604),(244,549),(353,526),(380,526),(471,558),(580,576),(589,535),(698,535),(807,508),(941,454),
          (941,704),(807,722),(716,731),(707,733),(648,735),(589,740),(489,735),(416,713),(389,695),(253,717),(225,717),(198,704),(148,695),(125,681)],
}
def mask(k, grow):
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon(P[k], fill=1)
    m = np.asarray(im).astype(bool)
    return ndi.binary_dilation(m, iterations=grow) if grow else m
def feather(m, s=2.0):
    return np.clip(ndi.gaussian_filter(m.astype(np.float32), s), 0, 1)[..., None]
Mb, Mu, Ml = mask("base", 14), mask("up", 6), mask("lift", 6)
# shared revealed fill: lift raw where lift has no hand, else up raw
R = np.where(mask("lift", 0)[..., None], up, lift)
base_fill = plate * (1 - feather(Mb, 3)) + R * feather(Mb, 3)
for k, src, M in (("up", up, Mu), ("lift", lift, Ml)):
    f = feather(M, 1.5)
    out = base_fill * (1 - f) + src * f
    Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(f"{EP}/step2/shots/01/01_hand-{k}.png")
    ch = np.abs(out - plate).max(2) > 12
    print(k, "changed px", int(ch.sum()))
