"""One clock for picture AND sound of hook v11.7 (Sourabh on v11.6): the footsteps were lost under the flashes and
thunder, so the night's second half is re-ordered: SH1 flash + thunder, SH2 flash + thunder, then the footsteps ALONE
(no light, no thunder), faint and rising over about 2.7 s toward the door while the camera creeps to the gap; they
stop dead at the door; one bangle clink; the hair at the gap in the dark; ONE flash in which her milky eye shows in the
gap (EG1, EG2 after it) with a short soft roll; 0.5 s of quiet; the ring (J-cut, as v11.6). The empty flash is dropped
(night under 14 s). The morning as v11.6, moved +1.4 s.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/cues_v117.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
P = H.parents[1]
FPS = 30
VERSION = "v11.9"  # v11.8 + QA v11.7 fixes (steps on a phone, the lit gap, the eye graded, the hair, the muffled dream ring)


def fr(t):
    return int(t * FPS + 0.5 + 1e-9) / FPS


FLASH_HARD = [1.6, 1.6, 0.08, 0.08, 1.3, 1.25, 1.15, 1.0, 0.7, 0.45, 0.28, 0.16, 0.08, 0.04]
FLASH1 = [round(v * 0.9, 3) for v in FLASH_HARD]   # the shadow (SH1's) on D1's flash
FLASH2 = FLASH_HARD                                  # the closer shadow (SH2's)
FLASH_EYE = ([1.3, 1.25, 1.15, 1.1, 0.06, 0.06] + [1.2, 1.15, 1.1, 1.05, 1.05, 1.0, 1.0, 1.0, 0.98, 0.96, 0.95, 0.95]
             + [0.7, 0.45, 0.25, 0.12, 0.05])  # v11.9: pulse 4 on, 2 off, 12 held, 5-frame decay (0.77 s)
STEPS_T = [5.9, 6.45, 7.0, 7.55, 8.1, 8.6]  # the footsteps alone, closer each; the last one at the door
AFTER_DARK = 0.5

C = {k: fr(v) for k, v in dict(
    door=0.0,       # D0: the door shut, slow push; near silence, the bed low
    d1=1.4,         # D1: the slit (the night's only drawing change); the creak
    gust=2.1,       # the one gust; the camera drifts toward the curtain (CB1..CB3, dissolved)
    w1=2.4,
    sh3a=3.0,
    flash1=3.6,     # flash on D1 + the first shadow; thunder 1
    flash2=5.0,     # flash on D1 + the closer shadow; thunder 2 (its roll gone by 5.8)
    steps=5.9,      # the footsteps alone, faint, rising; the camera holds on the door and creeps to the gap
    silence=8.6,    # the last step, at the door: it stops dead and so does everything (room tone only)
    clink=9.05,     # one bangle clink; the hair at the gap from here, in the dark
    eye=9.8,        # ONE flash: her milky eye in the gap (EG1); a short soft roll; the eye gone with the light (EG2)
    light_up=11.1,  # the bell bursts in (0.5 s of quiet after the 0.77 s eye flash): punch-in, 2 px jolt
    cut=13.00,       # hard cut 0.1 s into ring 3 to YA: asleep, the ring clear in the morning room
    yb=13.50,
    yc=13.80,
    y1=14.05,
    y2=14.60,
    ring_stop=14.85,  # his fingers reach the phone (0.15 s into ring 5)
    cooker=15.30,
    y3=15.80,
    pv=17.00,
    pv_push=17.60,
    y4=19.00,
    end=20.80,
).items()}

SHOTS = [
    ("door", "D0", "dark"),
    ("d1", "D1", "dark"),
    ("flash1", "D1", "flash1"),
    ("flash2", "D1", "flash2"),
    ("steps", "D1", "dark"),
    ("eye", "D1", "eye"),
    ("cut", "YA", "day"),
    ("yb", "YB", "day"),
    ("yc", "YC", "day"),
    ("y1", "Y1", "day"),
    ("y2", "Y2", "day"),
    ("y3", "Y3", "day"),
    ("pv", "PV", "day"),
    ("y4", "Y4", "day"),
]


def segment_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t + 1e-6 >= C[s[0]]:
            cur = s
    return cur


if __name__ == "__main__":
    (H / f"cues_{VERSION.replace('.', '')}.json").write_text(json.dumps({"fps": FPS, "cues": C, "shots": SHOTS}, indent=1))
    for k, v in sorted(C.items(), key=lambda kv: kv[1]):
        print(f"{v:6.2f} {k:10s} {' '.join(f'{p} ({m})' for (c, p, m) in SHOTS if c == k)}")
