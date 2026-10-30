"""One clock for picture AND sound of hook v11.3 (coordinator brief 2026-10-28 on Sourabh's v11.2 notes: "where is the
fear?", Beta too mature and dramatic, the morning too rushed). The dream: D0, D1, W1, then the SH set (a tall
long-haired shadow inside his room, closer each flash, then hair at the gap), the whisper "Beta..." in the silence, the
bell inside the dream; a longer, lighter morning with the younger Beta (Y1..Y4) and the call log (PV).
Times are the brief's, moved by up to 0.3 s: the bell's double-ring cadence puts the cut 0.1 s into ring 3 at 11.3.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/cues_v113.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
P = H.parents[1]
FPS = 30
VERSION = "v11.5"  # v11.4 with no words: the whisper out, one close bangle clink in the silence (Sourabh)


def fr(t):
    return int(t * FPS + 0.5 + 1e-9) / FPS


FLASH_HARD = [1.6, 1.6, 0.08, 0.08, 1.3, 1.25, 1.15, 1.0, 0.7, 0.45, 0.28, 0.16, 0.08, 0.04]
FLASH1 = [round(v * 0.9, 3) for v in FLASH_HARD]  # SH1: the shadow inside the room
FLASH2 = FLASH_HARD                                 # SH2: closer, over the bed
FLASH3 = [0.8, 0.8, 0.15, 0.55, 0.45, 0.35, 0.25, 0.15, 0.08, 0.04]  # SH3 lit weakly: the room empty
AFTER_DARK = 0.5

C = {k: fr(v) for k, v in dict(
    door=0.0,       # D0 door shut, slow push; near silence, the bed low
    d1=1.4,         # D1 the slit; the creak
    gust=2.1,       # the one wind gust rises (peak 2.75, on the curtain)
    w1=2.4,         # W1 the curtain
    sh3a=3.0,       # SH3 dark (the door turned a little further: it is still creaking open)
    flash1=3.6,     # SH1 flash: a tall long-haired shadow inside his room; thunder 1
    sh3b=4.1,       # SH3 dark
    flash2=5.0,     # SH2 flash: closer, head over the bed, the clawed arm; thunder 2
    sh3c=5.5,       # SH3 dark
    flash3=6.3,     # SH3 weak flash: empty; the distant roll
    sh4=6.8,        # SH4 dark: hair strands at the gap
    silence=7.3,    # HARD cut of the sound to silence; a slow creeping push on SH4 toward the gap
    whisper=8.4,    # the close whisper "Beta..."
    light_up=9.4,   # the bell bursts in (inside the dream), 1 to 2 px jolt
    cut=11.3,       # hard cut 0.1 s into ring 3 to Y1: startled awake
    ring_stop=11.9,  # the ring stops by itself, 0.1 s into ring 4
    y2=12.4,        # Y2 reaching for the phone
    cooker=12.9,    # one cooker whistle through the wall (an ordinary morning)
    y3=13.6,        # Y3 reading (phone in his right hand)
    pv=14.8,        # PV his POV: the recents list (Mummy 8:04 AM first)
    pv_push=15.4,   # push and highlight onto Nani 3:12 AM
    y4=16.8,        # Y4 his frown tightening, held 1.8 s (QA v11.3 #10)
    end=18.6,
).items()}

SHOTS = [
    ("door", "D0", "dark"),
    ("d1", "D1", "dark"),
    ("w1", "W1", "dark"),
    ("sh3a", "SH3", "dark"),
    ("flash1", "SH1", "flash1"),
    ("sh3b", "SH3", "dark"),
    ("flash2", "SH2", "flash2"),
    ("sh3c", "SH3", "dark"),
    ("flash3", "SH3", "flash3"),
    ("sh4", "SH4", "dark"),
    ("cut", "Y1", "day"),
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
    (H / f"cues_{VERSION[:5].replace('.', '')}.json").write_text(json.dumps({"fps": FPS, "cues": C, "shots": SHOTS}, indent=1))
    for k, v in sorted(C.items(), key=lambda kv: kv[1]):
        print(f"{v:6.2f} {k:10s} {' '.join(f'{p} ({m})' for (c, p, m) in SHOTS if c == k)}")
