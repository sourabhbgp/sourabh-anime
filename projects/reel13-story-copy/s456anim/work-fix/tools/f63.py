"""63 (S6-02b deep wide): the pair as 62 now shows it (dabba open, lid flat left, his hands either side; his wet eyes and
small smile; the bully's sulk; the classmates look down). Codex edit of a 480 px crop around the pair, registered on
its ring, changed pixels only. Writes shots/63/02b-open.png + seq.json (the build then uses it for shot 63)."""
import json
from PIL import Image
from fx import *
CB = (240, 620, 720, 1100)
P = load(PRJ / "board/frames/S6-02b.png"); H, W = P.shape[:2]
E = P.copy()
E[CB[1]:CB[3], CB[0]:CB[2]] = np.asarray(Image.open(RAW / "63-pair.png").convert("RGB").resize(
    (CB[2] - CB[0], CB[3] - CB[1]), Image.LANCZOS)).astype(np.float32)
ring = box(H, W, CB[0] + 6, CB[1] + 6, CB[2] - 6, CB[3] - 6) & ~box(H, W, CB[0] + 30, CB[1] + 30, CB[2] - 30, CB[3] - 30)
d, dx, dy = comp.best_shift(P, E, ring, 8); E = comp.shift(E, dx, dy); E += (P[ring] - E[ring]).mean(0)
zone = box(H, W, CB[0] + 24, CB[1] + 24, CB[2] - 24, CB[3] - 24)
m = changed(P, E, zone, thr=20, grow=5, close=6, minsz=40)
D = blend(P, E, m, 2.0)
out = S4 / "shots/63"; out.mkdir(exist_ok=True)
save(out / "02b-open.png", D)
json.dump([{"img": "02b-open.png", "from": 44.7, "beat": "S6-02b deep wide, pair as 62 (fix1): dabba open, wet eyes, sulk"}],
          open(out / "seq.json", "w"), indent=1)
print("63", (dx, dy, round(float(d), 1)), "matte", int(m.sum()))
sheet([P, D], CB, CHK / "f63.jpg", 1.2)
