import importlib.util, sys
from pathlib import Path
import numpy as np
V = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14")
sys.argv = ["x", "/tmp/none", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14l", V / "render_r14l.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
R13, R10, R8 = L.R13, L.R10, L.R8
log = []
Z = np.zeros((10, 10, 3), np.float32)
def s9(k):
    nm = next((n for n, a, b, _ in R10.SH9 if a <= k <= b), None)
    log.append(("s9", k, nm)); return Z
def s10(k):
    log.append(("s10", k, None)); return Z
def s8(k):
    log.append(("s8", k, None)); return Z
R10.scene9, R10.scene10, R10.scene8 = s9, s10, s8
_view = R8.view
for mod in (R8, R10):
    pass
prev = None
for x in range(2280, 2900):
    fr = x + 603
    log.clear()
    try:
        L.R14F.R14E.BR.clear(); L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = fr
        R13.frame13(fr)
    except Exception as e:
        log.append(("err", repr(e)[:80], None))
    print(x, fr, log)
