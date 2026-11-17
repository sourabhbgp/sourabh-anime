"""Lean-smooth chain (worker s2lean, 2026-11-18). The lean's drawings D7..D1, made BACKWARD from the locked end plate
P599 (= what v14 shows on v11 frame 599: S2-16c + the first sobs drawing). Each drawing is a Codex in-place edit of
the composite after it, then composited back with a tight matte: only what changed inside the zone (his head/neck,
her left forearm + hand, what they uncover) comes from the drawing; every other pixel is the composite's = P599's.
  .venv-parler/bin/python chain.py [from_k]      (7 = start from P599; lower = redo from that step; --cand X)
Out: draw/D{k}{cand}.png (Codex), comp/D{k}.png (the frames used), comp/matte-D{k}.png, chain.json
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE))
import track                                                    # noqa: E402

ZONE = (250, 400, 705, 1140)        # x0, y0, x1, y1 (plate px): his head sweep + her left forearm sweep
HERFACE = (648, 440, 941, 742)      # her face and hair: always the plate's
KEEP = ("Edit image 1 in place. It is one drawing of a hand-drawn anime film. The new drawing is the drawing just BEFORE "
        "it in the same shot, so everything that does not move must match image 1 exactly, pixel for pixel: the same "
        "camera, framing and size; the whole room; the mother's head, hair, face, expression, neck, braid, her whole "
        "pink saree with its drape and maroon border exactly as drawn, her maroon blouse, her RIGHT arm round his back "
        "and her right hand on his far shoulder, her LEFT upper arm, its maroon sleeve and her left ELBOW (the elbow "
        "stays at exactly the same point), her torso and lap; the young man's WHOLE body below the neck: the navy "
        "t-shirt, the yellow collar in exactly the same place and shape, both shoulders, both arms, hands, shorts, "
        "legs. His torso does not straighten, turn or shift. The same anime cel style, sharp clean outlines, same "
        "colours and light. ONLY TWO THINGS MOVE, each by one small step: "
        "1. HIS HEAD with his neck: {head} Same head size, same messy black hair. "
        "2. THE MOTHER'S LEFT FOREARM AND HAND (the forearm hinges at the fixed elbow): {hand} "
        "Where his head or her forearm no longer cover something, draw what is behind, continuing image 1 exactly "
        "(her shoulder with the same saree drape, her neck and collarbone, the same braid, the same blouse, the wall "
        "and the window sill). His face: {face} Her left hand: five fingers, thumb on the correct side, two gold "
        "bangles on the wrist. {guide}No text, no motion lines, no blur, no double outlines. Same 9:16 picture as image 1.")
FACE = ("where it shows, his eyes are cast down and almost closed under the fringe, wet lower lids, inner brows raised, "
        "mouth closed, heartbroken, holding the cry in; no streaming tears.")
GUIDE = ("Image 2 is another drawing of this shot, used ONLY to read how his head and face look at this angle and "
         "about where her left hand is: do NOT copy its bodies, clothes, saree, positions or room; those come from "
         "image 1. ")
P = "work/plates/"
STEPS = {
    7: dict(head="it has NOT quite landed yet. Lift it a little, about 2 to 3 cm, off her shoulder, so a narrow gap "
                 "shows between his hair and her neck and shoulder. It is still tilted strongly toward her, almost "
                 "lying down.",
            hand="her hand has lifted about 2 cm off his hair, the fingers open and a little spread, hovering just "
                 "over the same spot of his head, about to settle on it.",
            face="still hidden as in image 1 (only his ear, jaw and the edge of his cheek show).", guide=None),
    6: dict(head="lift it one step more than in image 1: another 4 cm up and away from her shoulder (toward the upper "
                 "left of the picture), turning about the base of his neck. It is tilted toward her about 60 degrees "
                 "from upright and does not touch her.",
            hand="her hand has drawn back a little more: open beside the side of his head, about 4 cm from his hair, "
                 "palm toward his head, reaching for it.",
            face="a little of his cheek and his closed eye begin to show under the fringe; " + FACE, guide="S2-16bc-lean-2"),
    5: dict(head="lift it one step more than in image 1: another 4 to 5 cm up and to the left, turning about the base "
                 "of his neck. It is tilted toward her about 50 degrees from upright, his forehead pointing at her "
                 "collarbone, a clear gap between his head and her shoulder.",
            hand="her forearm has swung a little lower: the open hand at the height of his ear and cheek, palm toward "
                 "him, not touching him yet.",
            face=FACE, guide="S2-16bc-lean-1"),
    4: dict(head="lift it one step more than in image 1: another 4 to 5 cm up and to the left, turning about the base "
                 "of his neck. It hangs forward and is tilted toward her about 40 degrees from upright.",
            hand="her forearm has swung a little lower: the open hand at the height of his jaw and neck, palm toward "
                 "him, fingers relaxed, not touching him.",
            face=FACE, guide="S2-16b"),
    3: dict(head="lift it one step more than in image 1: another 4 to 5 cm up and to the left, turning about the base "
                 "of his neck. It hangs forward and is tilted toward her about 30 degrees from upright.",
            hand="her forearm has swung a little lower: the open hand at the height of the top of his near shoulder, "
                 "palm toward him, fingers relaxed, on its way up.",
            face=FACE, guide="S2-16b"),
    2: dict(head="lift it one step more than in image 1: another 4 cm up and to the left, turning about the base of "
                 "his neck. It hangs forward a little and is tilted toward her about 20 degrees from upright.",
            hand="her forearm has swung a little lower: the open hand beside his near sleeve, just below his near "
                 "shoulder, palm toward him, fingers relaxed, on its way up.",
            face=FACE, guide="S2-16ab-lean-1"),
    1: dict(head="lift it one step more than in image 1: another 3 to 4 cm up and to the left, turning about the base "
                 "of his neck. It is almost upright on his own neck above the yellow collar, hanging forward a little, "
                 "tilted only about 12 degrees toward her.",
            hand="her forearm has swung a little lower: the open hand low, by his near upper arm at the yellow sleeve "
                 "band, palm toward him, fingers relaxed, on its way up.",
            face=FACE, guide="S2-16ab-lean-1"),
}


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def shift_of(a, b):
    """Integer + parabola shift of b against a on the room (top rows) by phase correlation."""
    ga, gb = a[:380].mean(2), b[:380].mean(2)
    fa, fb = np.fft.rfft2(ga - ga.mean()), np.fft.rfft2(gb - gb.mean())
    r = fa * np.conj(fb)
    c = np.fft.irfft2(r / (np.abs(r) + 1e-6), s=ga.shape)
    y, x = np.unravel_index(np.argmax(c), c.shape)
    dy = y if y < ga.shape[0] / 2 else y - ga.shape[0]
    dx = x if x < ga.shape[1] / 2 else x - ga.shape[1]
    return int(dx), int(dy), float(c.max())


def matte(base, d):
    diff = np.abs(d - base).max(2)
    g = ndi.gaussian_filter(diff, 2.5)
    m = g > 20
    z = np.zeros_like(m)
    z[ZONE[1]:ZONE[3], ZONE[0]:ZONE[2]] = True
    z[HERFACE[1]:HERFACE[3], HERFACE[0]:HERFACE[2]] = False
    m &= z
    m = ndi.binary_opening(m, iterations=2)
    m = ndi.binary_closing(m, iterations=7)
    m = ndi.binary_fill_holes(m)
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 700])
    m = ndi.binary_dilation(m, iterations=3) & z
    return np.clip(ndi.gaussian_filter(m.astype(np.float32), 1.2), 0, 1)


def step(k, cand="a"):
    base_p = HERE / "P599.png" if k == 7 else HERE / "comp" / f"D{k + 1}.png"
    out = HERE / "draw" / f"D{k}{cand}.png"
    s = STEPS[k]
    prompt = KEEP.format(head=s["head"], hand=s["hand"], face=s["face"], guide=GUIDE if s["guide"] else "")
    if not out.exists():
        cmd = ["python3", "scripts/codex_image.py", "--id", f"D{k}{cand}", "--prompt", prompt, "--aspect", "9:16",
               "--out", str(out.relative_to(ROOT)), "--ref", str(base_p.relative_to(ROOT))]
        if s["guide"]:
            cmd += ["--ref", str((HERE / P / f"{s['guide']}.png").relative_to(ROOT))]
        subprocess.run(cmd, cwd=ROOT, check=True)
    base, d = load(base_p), load(out)
    dx, dy, peak = shift_of(base, d)
    if (dx, dy) != (0, 0) and abs(dx) < 12 and abs(dy) < 12:
        d = np.roll(d, (dy, dx), (0, 1))
    m = matte(base, d)
    comp = base * (1 - m[..., None]) + d * m[..., None]
    (HERE / "comp").mkdir(exist_ok=True)
    Image.fromarray(np.clip(comp + 0.5, 0, 255).astype(np.uint8)).save(HERE / "comp" / f"D{k}.png")
    Image.fromarray((m * 255).astype(np.uint8)).save(HERE / "comp" / f"matte-D{k}.png")
    tr = track.measure(Image.open(HERE / "comp" / f"D{k}.png"))
    tb = track.measure(Image.open(base_p))
    out_zone = np.abs(d - base).max(2)
    row = dict(k=k, cand=cand, shift=[dx, dy], peak=round(peak, 3), matte_pct=round(float(m.mean() * 100), 2),
               head=tr, step=[round(tr["x"] - tb["x"], 1), round(tr["y"] - tb["y"], 1)],
               torso_diff=round(float(out_zone[1150:1500, 100:500].mean()), 2))
    print(json.dumps(row), flush=True)
    return row


if __name__ == "__main__":
    k0 = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 7
    k1 = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 1
    cand = sys.argv[sys.argv.index("--cand") + 1] if "--cand" in sys.argv else "a"
    log = HERE / "chain.json"
    rows = json.load(open(log)) if log.exists() else {}
    for k in range(k0, k1 - 1, -1):
        rows[str(k)] = step(k, cand)
        json.dump(rows, open(log, "w"), indent=1)
