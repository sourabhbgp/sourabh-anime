"""One clock for picture AND sound of hook v11.6 (Sourabh on v11.5, 2026-10-28): the night is ONE drawing, D1 (D0 only for
the shut door at the start, same camera); every night beat is a camera move on it plus composited regions and light:
the curtain region (CB1..CB3, when drawn), the shadows from SH1/SH2 laid on D1's flash, SH4's hair at the gap, the
lightning. The morning starts asleep and wakes (YA asleep, YB eyes squeezed, YC eyes half open with a jolt, Y1 eyes
open), and the phone keeps ringing on the pillow (lit screen, the buzz) until his fingers reach it in Y2.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/cues_v116.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
P = H.parents[1]
FPS = 30
VERSION = "v11.6"


def fr(t):
    return int(t * FPS + 0.5 + 1e-9) / FPS


FLASH_HARD = [1.6, 1.6, 0.08, 0.08, 1.3, 1.25, 1.15, 1.0, 0.7, 0.45, 0.28, 0.16, 0.08, 0.04]
FLASH1 = [round(v * 0.9, 3) for v in FLASH_HARD]   # the shadow (SH1's) on D1's flash
FLASH2 = FLASH_HARD                                  # the closer shadow (SH2's)
FLASH3 = [0.7, 0.7, 0.12, 0.45, 0.4, 0.3, 0.2, 0.12, 0.06, 0.03]  # the empty flash: no shadow
AFTER_DARK = 0.5

C = {k: fr(v) for k, v in dict(
    door=0.0,       # D0: the door shut, slow push; near silence, the bed low
    d1=1.4,         # D1: the slit (the only drawing change of the night); the creak
    gust=2.1,       # the one gust; the camera drifts toward the curtain (CB1..CB3 lift it, when drawn)
    w1=2.4,         # (cue kept for the mix: the curtain beat)
    sh3a=3.0,       # the camera back toward the door
    flash1=3.6,     # flash on D1 + SH1's shadow; thunder 1
    sh3b=4.1,
    flash2=5.0,     # flash on D1 + SH2's shadow (closer, the claw); thunder 2
    sh3c=5.5,
    flash3=6.3,     # the empty flash: D1 lit, no shadow
    sh4=6.8,        # SH4's hair strands appear at the gap (in the dark)
    silence=7.3,    # HARD cut of the sound; a creeping push toward the gap
    clink=8.4,      # one soft close bangle clink
    light_up=9.4,   # the bell bursts in (inside the dream): punch-in and a 2 px jolt
    cut=11.3,       # hard cut mid-ring to YA: asleep, the ring loud in the morning room
    yb=11.8,        # YB: eyes squeezed
    yc=12.1,        # YC: eyes half open, head lifting, 2 to 3 px jolt
    y1=12.35,       # Y1: eyes open
    y2=12.9,        # Y2: reaching for the phone
    ring_stop=13.15,  # the ring stops as his fingers reach the phone (Mummy hung up): 0.15 s into ring 5
    cooker=13.6,    # one cooker whistle through the wall
    y3=14.1,        # Y3 reading
    pv=15.3,        # PV the recents list (Mummy 8:04 AM first)
    pv_push=15.9,   # push and highlight onto Nani 3:12 AM
    y4=17.3,        # Y4 the frown, held 1.8 s
    end=19.1,
).items()}

SHOTS = [
    ("door", "D0", "dark"),
    ("d1", "D1", "dark"),
    ("flash1", "D1", "flash1"),
    ("flash2", "D1", "flash2"),
    ("flash3", "D1", "flash3"),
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
