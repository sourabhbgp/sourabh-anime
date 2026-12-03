"""Shot 05 (27.73-31.67): he takes the tiffin. start2 = her open palms raised under the bundle (she holds it out),
his hands low and open; midA2 half way up; mid12 his open hands touch its sides; grip2 his hands close on it (her
palms still under it) on the cloth sound 28.75; the plate S3-05a 28.95 = the weight goes into his hands (her palms
drop a little away, as in the plate). Each hands drawing = the plate with only the hands zone pixels that changed
(diff matte); the bundle, his body, head and her arm above stay the plate. Then on the plate's locked head (dry
eyes): one blink, the in-breath, "Thank you, Mummy." python s05.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from s05face import *  # noqa

O = WB / "out05"
HZ = box(40, 960, 720, 1430)                      # both characters' hands and forearms, under his chin line


BUN = ell(452, 1115, 152, 104) | box(322, 938, 588, 1016)   # the bundle: always the plate's pixels (no boil)


def skin(A):
    r, g, b = A[..., 0], A[..., 1], A[..., 2]
    mx = A.max(2); sat = (mx - A.min(2)) / (mx + 1)
    return (r > 120) & (sat > 0.36) & (r - g > 35) & (r - g < 105) & (g - b > 30)


def fill(m, grow=3):
    m = ndi.binary_opening(m, iterations=1); m = ndi.binary_closing(m, iterations=4); m = ndi.binary_fill_holes(m)
    lab, k = ndi.label(m)
    if k:
        sz = ndi.sum(m, lab, range(1, k + 1)); m = np.isin(lab, 1 + np.where(sz > 120)[0])
    return ndi.binary_dilation(m, iterations=grow)


RING = box(620, 0, 941, 900) | box(0, 0, 941, 300)
HANDP = BUN & (box(286, 1078, 404, 1224) | box(526, 1072, 618, 1220))   # where his plate hands lie on the bundle


def al(n):
    E, info = align_full(P5, load(O / f"{n}.png"), RING, 12)
    print(f"  {n}: {info}")
    return E


# start2 over the plate: outside the bundle what changed; on the bundle only the bands his plate hands covered
S2 = al("start2")
m0 = (diff_mask(P5, S2, HZ, thr=24, grow=4, minsz=150, close=5) & ~BUN) | HANDP
D = {"05-start2": blend(P5, S2, m0, 1.5)}
# the in-betweens are Codex edits OF start2 (same bundle): only what changed against start2 (his hands) goes on top
for n in ("midA2", "mid12", "grip2"):
    E = al(n)
    m = diff_mask(S2, E, HZ, thr=26, grow=4, minsz=150, close=5)
    D["05-" + n] = blend(D["05-start2"], E, m, 1.5)
    print(f"    matte {int(m.sum())} px")
G2 = al("grip2"); DR = al("drop")                     # her palms half way down (an edit OF grip2)
md = diff_mask(G2, DR, HZ, thr=26, grow=4, minsz=150, close=5)
D["05-drop"] = blend(D["05-grip2"], DR, md, 1.5)
for n in D:
    assert_local(P5, D[n], HZ | BUN, n)
D["05-plate"] = P5.copy()
T = json.load(open(S3 / "timing-s3.json"))
SH = [s for s in T["shots"] if s["id"] == "05"][0]
T0, T1 = SH["start"], SH["end"]
L = 29.91 - 12.173                     # "Thank you, Mummy.": old chart anchor + the take shift (envelope correlation)
# retimed scene (2026-12-02): the shot is 1.8 s and the cloth sound is at 17.3, so it opens with his hands at the
# bundle's sides (mid12, inside the 4-frame dissolve), grips on the sound, her palms drop (drop, plate) as the weight
# goes into his hands at 17.7. start2/midA2 (the rise) are drawn but have no time any more.
HANDS = [(T0, "05-mid12"), (round(T0 + 2 / 30, 3), "05-grip2"), (17.6, "05-drop"), (17.7, "05-plate")]
# fix round 1 (QA HALF1-V1 VISUAL #4 #7, TECH #9): no blink at the start (it read as a smug side glance); the whole
# "Thank you, Mummy." charted from the stem (S3-voice.wav, 20 ms bands): in-breath 17.70-17.87, Th 17.90, a 17.94-18.04,
# nk 18.06-18.16, k-you 18.18-18.36, M 18.38-18.46, u 18.48-18.54, mm 18.56-18.64, my (ee) 18.66-18.78, tail to 18.9.
# Shapes lead the sound by about 1 frame; closed on both m's.
O2 = "o2" if "o2" in FACE5 else "o"
EE2 = "ee2" if "ee2" in FACE5 else "ee"
FACEK = [(T0, None), (17.667, "slight"), (17.867, "aa"), (18.033, "slight"), (18.167, O2), (18.367, None),
         (18.467, "aa"), (18.533, None), (18.633, EE2), (18.8, "slight"), (18.867, None)]


def at(track, t):
    v = track[0][1]
    for tt, x in track:
        if tt <= t + 1e-6:
            v = x
    return v


ev = sorted({round(t, 3) for tr in (HANDS, FACEK) for t, _ in tr if T0 <= t < T1})
keep = []
for t in ev:
    while keep and t - keep[-1] < 2 / 30 - 1e-3:
        keep.pop()
    keep.append(t)
TL = []
for t in keep:
    h, f = at(HANDS, t), at(FACEK, t)
    name = h + (f"-{f}" if f else "")
    if name not in D:
        D[name] = put(D[h], f)          # face patches lie above the hands zone: independent
    if not TL or TL[-1][0] != name:
        TL.append((name, t))

if __name__ == "__main__":
    if sys.argv[1] == "check":
        for n, t in TL:
            print(f"{t:7.3f} {n}")
    else:
        seq = write_shot("05", D, TL); print(len(seq), "entries", len({k for k, _ in TL}), "drawings")
