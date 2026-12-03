"""Shot 52 (23.77-26.47): flame under the tawa flickers (plate, f2, f3 in an irregular order every 3-4 frames), her
lips part slightly at 25.4 and stay (silent). Eyes closed throughout (the plate's). Writes s456anim/shots/52."""
import os, random, sys
import numpy as np
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-d/tools")
from d import patch, compose, write_seq, alpha_of, FR, WD  # noqa: E402

FPS = 30
real = lambda p: __import__("os").path.exists(p) and __import__("os").path.getsize(p) > 0
S, E = 23.77, 26.47
pp = f"{WD}/p52"
ZF = [[690, 1355, 941, 1412]]
ZL = [[400, 1230, 560, 1300]]


def patches():
    os.makedirs(pp, exist_ok=True)
    for n in ["f2", "f3"]:
        if real(f"{WD}/raw/52{n}.png"):
            patch(FR("02a"), f"{WD}/raw/52{n}.png", ZF, f"{pp}/{n}.png", key="52flame", thr=10, edge=True)
    if real(f"{WD}/raw/52lips.png"):
        patch(FR("02a"), f"{WD}/raw/52lips.png", ZL, f"{pp}/lips.png", key="52lips", thr=8, grow=4, feather=3)


def cycle(states, t0, t1, rng):
    out, t, cur = [], t0, None
    while t < t1 - 1e-6:
        nxt = rng.choice([s for s in states if s != cur])
        out.append((round(t * FPS), nxt))
        cur = nxt
        t += rng.choice([3, 4]) / FPS
    return out


def at(lst, f):
    return [s for fr, s in lst if fr <= f][-1]


def build():
    rng = random.Random(52)
    flame = cycle(["P"] + [n for n in ["f2", "f3"] if os.path.exists(f"{pp}/{n}.png")], S, E, rng)
    flame[0] = (round(S * FPS), "P")
    lips = [(round(S * FPS), "P")] + ([(round(25.4 * FPS), "lips")] if os.path.exists(f"{pp}/lips.png") else [])
    ent, last = [], None
    for f in range(round(S * FPS), round(E * FPS)):
        st = (at(flame, f), at(lips, f))
        if st != last and (last is None or f - ent[-1][0] >= 2):
            ent.append((f, st))
            last = st
    out, cache = [], {}
    for f, st in ent:
        name = "52-" + "-".join(st)
        if name not in cache:
            cache[name] = compose(FR("02a"), [f"{pp}/{s}.png" for s in st if s != "P"])
        beat = ("flame " + st[0]) + (", lips parted" if st[1] == "lips" else "")
        out.append((name, cache[name], f / FPS, beat))
    allowed = np.zeros(cache[out[0][0]].size[::-1], bool)
    for n in ["f2", "f3", "lips"]:
        if os.path.exists(f"{pp}/{n}.png"):
            allowed |= alpha_of(f"{pp}/{n}.png")
    write_seq("52", out, FR("02a"), allowed)


if __name__ == "__main__":
    patches() if "patches" in sys.argv else build()
