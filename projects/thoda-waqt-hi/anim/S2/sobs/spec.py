"""Sobs pilot: the motion spec as a curve. lift(t) = how far his shoulder line (her hand on it) has travelled from rest at scene
time t, in SCREEN px on the 1080-wide frame (RESEARCH.md). Sound onsets measured on audio/S2/S2-FINAL-norain.wav."""
import math

CATCH = [(25.12, 12.0), (25.96, 16.0)]   # (sound onset s, travel px of the shoulder line)
RISE, HOLD, SINK = 2 / 24, 0.25, 0.45    # snatch up 2 frames, held trembling to the end of the sound, slow sink
TREMOR = (3.0, 8.0)                      # px, shakes a second during the hold: every third frame dips
BREATHS = [(27.00, 0.90, 3.7, 1.50), (29.45, 0.80, 3.0, 1.40)]   # (start, in s, px, out s); breath 1 in is doubled
END = 30.763


def ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def slow_out(x):                         # fast then slowing into rest
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 2.2


def catch(t, t0, amp):
    u = t - t0
    if u < 0:
        return 0.0
    if u < RISE:
        return amp * (u / RISE) ** 0.8
    if u < RISE + HOLD:
        return amp                       # the trembling hold: render.py shakes it (TREMOR)
    return amp * (1 - slow_out((u - RISE - HOLD) / SINK))


def breath(t, t0, tin, amp, tout, doubled):
    u = t - t0
    if u < 0 or u > tin + tout:
        return 0.0
    if u < tin:
        x = u / tin
        if doubled:                      # two stacked steps up with a short stall between (the shaky breath in)
            x = 0.55 * ease(x / 0.42) if x < 0.42 else (0.55 if x < 0.55 else 0.55 + 0.45 * ease((x - 0.55) / 0.45))
            return amp * x
        return amp * ease(x)
    return amp * (1 - ease((u - tin) / tout))


def lift(t):
    v = max(catch(t, t0, a) for t0, a in CATCH)       # catch 2 takes over before catch 1 has fully sunk
    for k, (t0, tin, amp, tout) in enumerate(BREATHS):
        v = max(v, breath(t, t0, tin, amp, tout, k == 0))
    return v


if __name__ == "__main__":
    for n in range(round(25.0 * 24), round(END * 24)):
        t = n / 24
        print(f"{t:6.3f} {lift(t):5.1f} " + "#" * round(lift(t) * 3))
