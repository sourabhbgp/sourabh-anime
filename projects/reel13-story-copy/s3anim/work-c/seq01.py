"""Shot 01 timeline -> s3anim/shots/01 (one PNG per unique layer combination)."""
import random
import sys
sys.path.insert(0, "projects/reel13-story-copy/s3anim/work-c")
from c import compose, write_seq, alpha_of, FR, WC  # noqa: E402
import numpy as np

FPS = 30
END = 4.23
pp = f"{WC}/p01"
rng = random.Random(31)


def cycle(states, t0, t1, first=None):
    out, t, cur = [], t0, first
    while t < t1 - 1e-6:
        nxt = rng.choice([s for s in states if s != cur])
        out.append((round(t * FPS), nxt))
        cur = nxt
        t += rng.choice([3, 4]) / FPS
    return out


# (frame, state) change lists per layer
flame = cycle(["P", "f2", "f3"], 0.0, 2.0, None) + [(60, "d1"), (67, "d2")] + cycle(["l1", "l2"], 78 / FPS, END, "d2")
flame[0] = (0, "P")
knob = [(0, "P"), (58, "k1"), (62, "k2b")]               # 1.90 wrist turns, 2.067 turned (burner falls from 2.0)
door = [(0, "P"), (67, "crack"), (75, "half"), (85, "open")]   # 2.233 crack, 2.50 half (squeak peak), 2.833 open
head = [(0, "P"), (101, "hm"), (108, "h1")]               # 3.40 half turn, 3.60 turned toward the door, held


def at(lst, f):
    return [s for fr, s in lst if fr <= f][-1]


frames = round(END * FPS)
entries, last = [], None
for f in range(frames):
    st = (at(door, f), at(flame, f), at(knob, f), at(head, f))
    if st != last:
        entries.append((f, st))
        last = st
out = []
cache = {}
for f, st in entries:
    name = "01-" + "-".join(st)
    if name not in cache:
        cache[name] = compose(FR("01a"), [f"{pp}/{s}.png" for s in st if s != "P"])
    out.append((name, cache[name], f / FPS))
allowed = np.zeros(alpha_of(f"{pp}/f2.png").shape, bool)
for n in ["f2", "f3", "d1", "d2", "l1", "l2", "k1", "k2b", "hm", "h1", "crack", "half", "open"]:
    allowed |= alpha_of(f"{pp}/{n}.png")
write_seq("01", out, FR("01a"), allowed)
for f, st in entries:
    print(f"{f / FPS:6.3f} {f:4d} {st}")
