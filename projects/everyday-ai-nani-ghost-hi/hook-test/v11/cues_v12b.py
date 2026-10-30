"""v12b = v12 with 1.8 s of near silence between the bangle clink and the eye flash (Sourabh: a slow zoom to the gap); the eye, the bell and everything after 1.07 s later. v12: One clock for picture AND sound of hook v12 (Sourabh, 2026-10-29): v11.9 with (1) the second shadow flash and its
thunder REMOVED (flash 1 + thunder 1 with the first shadow kept); (2) the footsteps and the bangle clink as before,
near silence under the slow zoom to the gap; (3) the eye flash with only a short soft roll, and the bell bursts in ON
the face (0.05 s after the flash starts; no 0.5 s quiet). The J-cut ring into the morning and the morning exactly as
v11.9, earlier. Night: steps 0.7 s earlier (the 1.4 s flash-2 block gone, 0.7 s of thunder-1 roll and quiet kept).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/cues_v12.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
P = H.parents[1]
FPS = 30
VERSION = "v12b"


def fr(t):
    return int(t * FPS + 0.5 + 1e-9) / FPS


FLASH_HARD = [1.6, 1.6, 0.08, 0.08, 1.3, 1.25, 1.15, 1.0, 0.7, 0.45, 0.28, 0.16, 0.08, 0.04]
FLASH1 = [round(v * 0.9, 3) for v in FLASH_HARD]   # the shadow (SH1's) on D1's flash
FLASH_EYE = ([1.3, 1.25, 1.15, 1.1, 0.06, 0.06] + [1.2, 1.15, 1.1, 1.05, 1.05, 1.0, 1.0, 1.0, 0.98, 0.96, 0.95, 0.95]
             + [0.7, 0.45, 0.25, 0.12, 0.05])  # v11.9: pulse 4 on, 2 off, 12 held, 5-frame decay (0.77 s)
STEPS_T = [5.2, 5.75, 6.3, 6.85, 7.4, 7.9]  # the footsteps alone, closer each; the last one at the door
AFTER_DARK = 0.5

DN = -0.7        # the night after flash 1 moves this much (flash 2 removed)
EYE = 9.8 + -0.7 + 1.07   # v12b: 1.8 s of near silence after the clink (8.37) for a slow zoom to the gap
LU = EYE + 2 / 30         # the bell: 2 frames after the eye flash starts
DM = LU - 11.1   # the ring and the whole morning move this much (-1.95)
C = {k: fr(v) for k, v in dict(
    door=0.0,       # D0: the door shut, slow push; near silence, the bed low
    d1=1.4,         # D1: the slit (the night's only drawing change); the creak
    gust=2.1,       # the one gust; the camera drifts toward the curtain (CB1..CB3, dissolved)
    w1=2.4,
    sh3a=3.0,
    flash1=3.6,     # flash on D1 + the first shadow; thunder 1 (its roll out by the steps)
    steps=5.9 + DN,      # the footsteps alone, faint, rising; the camera holds on the door and creeps to the gap
    silence=8.6 + DN,    # the last step, at the door: it stops dead (room tone only)
    clink=9.05 + DN,     # one bangle clink; the hair at the gap, in the dark; near silence under the slow zoom
    eye=EYE,             # ONE flash: her face/eye in the gap; a short soft roll under the bell
    light_up=LU,         # v12: the bell bursts in ON the face (0.05 s into the eye flash)
    cut=13.00 + DM,      # hard cut 0.1 s into ring 3 to YA: the morning (unchanged from here, moved DM)
    yb=13.50 + DM,
    yc=13.80 + DM,
    y1=14.05 + DM,
    y2=14.60 + DM,
    ring_stop=14.85 + DM,
    cooker=15.30 + DM,
    y3=15.80 + DM,
    pv=17.00 + DM,
    pv_push=17.60 + DM,
    y4=19.00 + DM,
    end=20.80 + DM,
).items()}

SHOTS = [
    ("door", "D0", "dark"),
    ("d1", "D1", "dark"),
    ("flash1", "D1", "flash1"),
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
