#!/usr/bin/env python3
"""Dump the scene 5 office plates exactly as the r14l chain builds them (PW x PH), for the s5 package.
Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14m/parts/s5/tools/dump_plates.py <outdir>"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R14 = Path(__file__).resolve().parents[4] / "r14"
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
sys.argv = [sys.argv[0], str(out), "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14l", R14 / "render_r14l.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
R8, R9 = L.R8, L.R13.R9
print("PW PH", R8.PW, R8.PH, "SH5", R9.SH5, "ARM", R9.ARM_I, R9.ARM_C, "SW", R9.SW_2B, R9.SW_2C, "F_S5", R9.F_S5)
for n in ("S5-02a", "S5-02b", "S5-02c", "S5-03a", "S5-03b", "S5-03i", "S5-03c"):
    Image.fromarray(np.clip(R8.load(n), 0, 255).round().astype(np.uint8)).save(out / f"{n}.png")
for k in (100, 140, 150, 152, 160, 170):
    Image.fromarray(np.clip(R9.plate5("s5-2", k), 0, 255).round().astype(np.uint8)).save(out / f"p2-{k:03d}.png")
for k in (200, 285, 287, 289, 290, 292, 300):
    Image.fromarray(np.clip(R9.plate5("s5-3", k), 0, 255).round().astype(np.uint8)).save(out / f"p3-{k:03d}.png")
print("done")
