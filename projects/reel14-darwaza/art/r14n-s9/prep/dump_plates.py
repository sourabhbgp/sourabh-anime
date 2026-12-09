"""dump the exact plates the chain loads for her face (S9-02a) and his close (S9-04c), plus 941x1672 refs for Codex"""
import importlib.util, sys
from pathlib import Path
import numpy as np
from PIL import Image
PRJ = Path("projects/reel14-darwaza")
sys.argv = ["x", "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("s9m", PRJ / "video/r14m/parts/s9/render_s9m.py")
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
out = PRJ / "art/r14n-s9/ref"
for n, nm in (("S9-02a", "her-plate"), ("S9-04c", "his-plate")):
    a = M.R8.load(n)
    im = Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))
    im.save(out / f"{nm}.png"); im.resize((941, 1672), Image.LANCZOS).save(out / f"{nm}-941.png")
    print(nm, im.size)
