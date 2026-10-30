"""One clock for picture AND sound of hook v11.2: the critic's clock (reviews/taste-hook-test-v11.0.md sections 2 and
6) as changed by Sourabh (2026-10-28): the night is HIS DREAM, so we never see him asleep and never see the phone at
night. The night is only the dream frames D0, D1, W1, D2, D3 (the bed corner is the dreamer's POV); the old bell
rings INSIDE the dream over the dark door slit; hard cut mid-ring to a short morning: MA (snaps awake, sweating),
he stays lying: ML (the phone above his face), PV (his POV: our call-log UI, a missed call from Nani), the end. Sound design: hook-test/SOUND-v11.md (v11.2).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/cues_v112.py
"""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
P = H.parents[1]
FPS = 30
VERSION = "v11.2"


def fr(t):
    return int(t * FPS + 0.5 + 1e-9) / FPS


# lightning (critic 2.4): harder flashes, peak 1.6x, on 2 frames, off 2, on 4, decay over 6
FLASH_HARD = [1.6, 1.6, 0.08, 0.08, 1.3, 1.25, 1.15, 1.0, 0.7, 0.45, 0.28, 0.16, 0.08, 0.04]
FLASH1 = [round(v * 0.85, 3) for v in FLASH_HARD]   # on W1: the room, him in the bed corner
FLASH2 = FLASH_HARD                                  # on D2: the feet shadow in the light bar (the strongest)
FLASH3 = [0.75, 0.75, 0.15, 0.5, 0.45, 0.35, 0.25, 0.15, 0.08, 0.04]  # on D3: smaller, distant, the bar empty
AFTER_DARK = 0.5  # s: after a flash the dark comes back a little darker (the eye adjusting)

C = {k: fr(v) for k, v in dict(
    door=0.0,       # D0 door shut, a hair line, slow push; near silence, the bed starts low
    d1=1.4,         # D1 a hand's-width slit (hard cut); one creak 0.7 s, stops dead
    gust=2.2,       # the one wind gust rises (peak about 2.7 on the curtain)
    w1=2.6,         # W1 the curtain billowing in, door at the slit, bed corner
    flash1=3.6,     # flash on W1, thunder 1
    d1b=4.2,        # D1 dark, hold; the bed rising
    flash2=5.0,     # D2: the feet shadow in the light bar; thunder 2 on flash frame 1
    d1c=5.5,        # D1 dark, hold
    flash3=6.5,     # D3: a smaller flash, the bar of light empty; distant roll 0.4 s later
    silence=7.3,    # D1 dark (cut back after the D3 flash); HARD cut of every sound to room tone; creeping push to the slit
    bangles=8.1,    # v11.2b only: one faint glass-bangle clink
    light_up=8.7,   # the old telephone bell bursts in over the dark slit (the hook's one hit); 2 px jolt on the first burst
    cut=10.6,       # hard cut 0.1 s into ring 3 (the cadence's long gap ends at 10.5) to MA: he snaps awake, sweating
    ring_stop=11.2,  # the ring stops mid-burst by itself, 0.1 s into ring 4 (a missed call)
    ml=11.5,        # ML: he stays lying, lifts the phone above his face
    cooker=11.7,    # one short cooker whistle through the wall
    pv=12.3,        # PV: his POV, the phone: our drawn recent-calls list (Mummy 8:04 AM, then Nani 3:12 AM in red)
    pv_push=12.9,   # after 0.6 s on the list (the eye reads Mummy first), a slow push and a soft highlight onto Nani
    end=14.4,       # the reel ends on the Nani row (about 1.5 s on it)
).items()}

SHOTS = [  # (start cue, panel, mode)
    ("door", "D0", "dark"),
    ("d1", "D1", "dark"),
    ("w1", "W1", "dark"),
    ("flash1", "W1", "flash1"),
    ("d1b", "D1", "dark"),
    ("flash2", "D2", "flash2"),
    ("d1c", "D1", "dark"),
    ("flash3", "D3", "flash3"),
    ("silence", "D1", "dark"),
    ("cut", "MA", "day"),
    ("ml", "ML", "day"),
    ("pv", "PV", "day"),
]


def segment_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t + 1e-6 >= C[s[0]]:
            cur = s
    return cur


if __name__ == "__main__":
    (H / "cues_v112.json").write_text(json.dumps({"fps": FPS, "cues": C, "shots": SHOTS}, indent=1))
    for k, v in sorted(C.items(), key=lambda kv: kv[1]):
        shot = [f"{p} ({m})" for (c, p, m) in SHOTS if c == k]
        print(f"{v:6.2f} {k:10s} {' '.join(shot)}")
