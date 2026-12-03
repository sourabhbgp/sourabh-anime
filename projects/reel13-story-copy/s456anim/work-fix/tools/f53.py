"""53 flip: two in-betweens (c4a: edge half lifted; c4c: half way from c4b up to 03b) and c5b (past vertical, the whole
disc above the tawa, half way down to the landing) replacing c5. Each = Codex edit registered on the drawing it came
from, changed pixels in the upper zone only (the flame, stove and clock stay the base drawing's), pasted onto that
base's flame variants. Then the flip is re-timed on twos."""
import json
from fx import *
SH = S4 / "shots/53"
ZONE_Y1 = 1160                                     # above the burner: the flame variants differ only below this
JOBS = {"c4a": ("53-c4a2", "53-c4", ["P", "f2"]),
        "c4c": ("53-c4c", "53-c4b", ["f2", "f3"]),
        "c5b": ("53-c5b", "53-c5", ["P", "f3"])}
for new, (raw, base, flames) in JOBS.items():
    A = load(SH / f"{base}-{flames[0]}.png"); H, W = A.shape[:2]
    zone = box(H, W, 0, 450, W, ZONE_Y1)
    E, info = reg(A, RAW / f"{raw}.png", box(H, W, 0, 1180, W, H) | box(H, W, 0, 0, W, 430))
    warm = lambda X: (X.mean(2) > 40) | (X[..., 0] - X[..., 2] > 35)   # paratha, hand (the tawa is blue-grey)
    lit = (warm(E) | warm(A)) & zone & (np.abs(A - E).max(2) > 20)   # paratha, hand, chimta
    lit = ndi.binary_opening(lit, iterations=1)
    lab, k = ndi.label(lit)
    sz = ndi.sum(lit, lab, range(1, k + 1)); lit = np.isin(lab, 1 + np.where(sz > 150)[0])
    m = ndi.binary_fill_holes(ndi.binary_closing(lit, iterations=25))
    m = ndi.binary_dilation(m, iterations=14) & zone          # old and new object plus their outlines and blur
    if new == "c5b":                                          # c5's old blur trail down at the rim (dark, not warm)
        m |= poly(H, W, [(560, 960), (760, 940), (830, 1050), (800, 1150), (600, 1150)]) & zone
    print(new, info, "matte", int(m.sum()))
    for f in flames:
        B = load(SH / f"{base}-{f}.png")
        save(SH / f"53-{new}-{f}.png", blend(B, E, m, 5.0))
seq = json.load(open(SH / "seq.json"))
keep = [e for e in seq if not (28.85 < e["from"] < 29.69)]
FLIP = [(28.9, "53-c4-f2.png", "lift the near edge"), (28.967, "53-c4a-P.png", "edge half lifted (fix1)"),
        (29.033, "53-c4b-f2.png", "lifting, paratha slanting up"), (29.1, "53-c4c-f3.png", "half way up to 03b (fix1)"),
        (29.167, "53-03b-f3.png", "held up mid-flip (03b)"), (29.267, "53-03b-f2.png", "held up mid-flip (03b)"),
        (29.4, "53-03b-P.png", "held up mid-flip (03b)"), (29.467, "53-c5b-P.png", "past vertical, whole disc above the tawa (fix1)"),
        (29.533, "53-c5b-f3.png", "past vertical (fix1)"), (29.633, "53-c5b-P.png", "past vertical (fix1)")]
seq = sorted(keep + [{"img": i, "from": t, "beat": b} for t, i, b in FLIP], key=lambda e: e["from"])
fr = [round(e["from"] * 30) for e in seq]; assert all(b - a >= 2 for a, b in zip(fr, fr[1:]))
json.dump(seq, open(SH / "seq.json", "w"), indent=1)
sheet([load(SH / n) for _, n, _ in FLIP[:5:1]] + [load(SH / "53-c5b-P.png"), load(SH / "53-c6-P.png")],
      (0, 560, 941, 1300), CHK / "f53.jpg", 0.4)
