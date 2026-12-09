import importlib.util, sys
from pathlib import Path
import numpy as np
from PIL import Image
V = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14")
O = Path("/private/tmp/claude-501/s/226154553389/scratchpad/s9/plates"); O.mkdir(exist_ok=True)
sys.argv = ["x", "/tmp/none", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14l", V / "render_r14l.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
R13, R10, R8 = L.R13, L.R10, L.R8
def sv(a, n): Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(O / f"{n}.png")
# her states
st = R10.LIP9M
print("LIP9M len", len(st), "nonzero k", [k for k,s in enumerate(st) if s][:5], "...")
print("states 119-340:", "".join(str(R8.st(st,k)) for k in range(119, 341)))
print("LIP9B 354-560:", "".join(str(R8.st(R10.LIP9B,k)) for k in range(354, 560)))
print("LIP9S 0-120:", "".join(str(R8.st(R13.LIP9S,k)) for k in range(0, 120)))
seen = {}
for k in range(119, 201):
    s = R8.st(st, k)
    if s not in seen:
        seen[s] = k; sv(R10.plate9("s9-2", k), f"her-s{s}")
sv(R13.R8.load("S9-02a"), "her-base")
for k, n in [(50, "s9-1"), (360, "s9-4"), (385, "s9-4"), (450, "s9-4"), (550, "s9-4"), (570, "s9-5")]:
    sv(R10.plate9(n, k), f"{n}-k{k}")
print("shapes", R13.R8.load("S9-02a").shape)
