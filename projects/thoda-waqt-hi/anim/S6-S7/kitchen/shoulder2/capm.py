"""quick: shoulder of raw candidate drawings / frames vs gif2 f253 (D07): steady.py's cap and the yoke box."""
import sys; from pathlib import Path
import numpy as np
from PIL import Image
import build_s2 as S
ref=S.L(S.G2/"frames24"/"0253.png")
for p in sys.argv[1:]:
    a=np.asarray(Image.open(p).convert("RGB").resize((941,1672),Image.LANCZOS),np.float32)
    print(Path(p).name, "cap", S.cap_pos(ref,a), "yoke", S.cap_pos(ref,a,S.YOKE))
