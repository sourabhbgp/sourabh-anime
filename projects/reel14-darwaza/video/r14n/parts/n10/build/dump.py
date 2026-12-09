"""Dump chain plates by name (as the chain loads them) to <outdir>/<name>.png"""
import sys; sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14n/parts/n10/build")
from pathlib import Path
import numpy as np
from PIL import Image
import chain
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
L = chain.load()
for n in sys.argv[2:]:
    try:
        a = L.R8.load(n)
    except Exception as e:
        print("FAIL", n, e); continue
    Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)).save(out / f"{n}.png"); print(n, a.shape)
