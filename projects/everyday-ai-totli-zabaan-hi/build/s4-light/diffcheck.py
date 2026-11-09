"""Diagnostics: register each in-place edit to its base (SIFT similarity on the whole frame) and map where they differ."""
import sys, os, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../s1-light"); import reg
P = os.path.abspath(f"{H}/../.."); B = f"{P}/board/chatgpt/s4-light"
def load(n):
    p = next(q for q in (f"{H}/new/{n}.png", f"{H}/new/cry2/{n}.png", f"{B}/v2/{n}.png", f"{B}/{n}.png") if os.path.exists(q))
    a = cv2.imread(p); return cv2.resize(a, (941, 1672), interpolation=cv2.INTER_LANCZOS4) if a.shape[:2] != (1672, 941) else a
pairs = [("SWL-0","SWL-A"),("SWL-A","SWL-B"),("SWL-0","SWL-B"),("CRY-B","CRY-A-BL")]
import sys as _s
if len(_s.argv)>1: pairs=[tuple(p.split(":")) for p in _s.argv[1:]]
tiles = []
for a, b in pairs:
    A = load(a); Bm = load(b)
    M, ni, med = reg.sift_sim(Bm, A); W = reg.warp(Bm, M, (941, 1672))
    d = np.abs(cv2.GaussianBlur(W, (0, 0), 2).astype(np.float32) - cv2.GaussianBlur(A, (0, 0), 2).astype(np.float32)).mean(2)
    print(f"{a:12s} {b:12s} inl {ni:5d} med {med:.2f} s {np.hypot(*M[:,0]):.4f} t {M[0,2]:+.1f} {M[1,2]:+.1f}  meandiff {d.mean():.2f}  >20 frac {(d>20).mean():.4f}")
    hm = cv2.applyColorMap(np.clip(d * 4, 0, 255).astype(np.uint8), cv2.COLORMAP_JET)
    t = cv2.addWeighted(A, 0.5, hm, 0.5, 0); cv2.putText(t, b, (10, 50), 0, 1.5, (255, 255, 255), 3)
    tiles.append(cv2.resize(t, (314, 558)))
while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]
cv2.imwrite(f"{H}/tmp/diffs.jpg", np.vstack(rows))
