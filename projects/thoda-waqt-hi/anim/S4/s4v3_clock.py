"""Scene 4 v3 clock: v2's clock with 10-frame fast days (2.4 a second, flash-safety margin) in the SAME frame span
(same scene length, same landing, same title time). Shared by build_s4_v3.py and audio/S4/mix_s4_v3.py.
v2 text below; v3 changes: ramp 18 > 42.8, 10-frame days 42.8 > 86, nights 34.6, 46, 56, 66, 76, 86, then the
landing as v2 (last night about f 105.6); rain off 43.5-48.5, yellow 58-64, bare 63-69, leaves fall 60-76, razai on
74.5-77.5 (room 74-78), bloom and sheet 102.5-108.5.


t in seconds: 0 = centre of the S3-12 > S4 dissolve, 7.25 = centre of the dissolve into Scene 5. f = 24 t (frames).
The file runs t = -0.35 .. 7.60.

The day phase p (cycles; frac(p) = 0 midnight, 0.2 dawn, 0.5 noon, 0.75 gold, 0.83 dusk) is the integral of a phase
speed v(f) (cycles a frame): still before f 18 (the last real rain), an accelerating ramp to 9-frame days by f 36,
9-frame days to f 86, then braking into the bloom morning (the last night about f 106, the first warm sun at f 120,
then a near-real-speed creep). Nights land on f 41, 50, 59, 68, 77, 86 (anchored so p(41) = 3.0).
Season changes are slow crossfades centred on the darkest frames (plan: "at dawn or in the darkest frames, never at
noon"): rain off 38.5-43.5, leaves off 55-61, razai on 66.5-69.5, bare > bloom and razai > sheet 102.5-108.5.
"""
import numpy as np

FPS = 24
T0, T1 = -0.35, 7.60
SCENE_END = 7.25
DIS = 0.7

V9 = 1.0 / 10.0                                # v3: the fast day is 10 frames (name kept for the code below)
# phase speed knots (frame, cycles a frame), linear between
VK = [(-20, 0.0), (18, 0.0), (42.8, V9), (86, V9), (89, 0.060), (100, 0.040), (110, 0.028), (120, 0.018),
      (124, 0.004), (130, 0.0008), (200, 0.0004)]
_FF = np.arange(-20.0, 200.0, 0.01)
_VV = np.interp(_FF, *zip(*VK))
_PP = np.concatenate([[0.0], np.cumsum((_VV[1:] + _VV[:-1]) * 0.5 * 0.01)])
_PP += 4.0 - np.interp(46.0, _FF, _PP)


def speed(f):
    return np.interp(f, *zip(*VK))


def phase(f):
    """Day phase in cycles (frac = time of day) at frame f (scalar or array)."""
    return np.interp(f, _FF, _PP)


def tl(f):
    """Time-lapse factor 0..1 (0 = real speed, 1 = 9-frame days)."""
    return np.clip(speed(f) / V9, 0, 1)


def night_cap(f):
    """Fast days only reach 70% of full night (flash safety); the slower ones go fully dark."""
    return float(np.interp(speed(f), [0.06, 0.10], [1.0, 0.70]))


# ---------------------------------------------------------------- the day curve
# frac(p):  0    .10   .20   .28   .36   .62   .70   .78   .86   .93  1.0
_PK = [0.0, 0.10, 0.20, 0.28, 0.36, 0.62, 0.70, 0.78, 0.86, 0.93, 1.0]
_NK = [1.0, 1.00, 0.35, 0.00, 0.00, 0.00, 0.00, 0.20, 0.75, 1.00, 1.0]
_DK = [0.0, 0.00, 0.55, 0.45, 0.00, 0.00, 0.30, 0.70, 0.25, 0.00, 0.0]
_GK = [0.0, 0.00, 0.00, 0.00, 0.00, 0.10, 1.00, 0.60, 0.00, 0.00, 0.0]      # gold (afternoon warm grade on day)


def day_weights(p, cap=1.0):
    """(day, dusk, night, gold, dawn) weights at phase p; the dusk plate serves dawn too (dawn = pink grade)."""
    q = p % 1.0
    n = float(np.interp(q, _PK, _NK)) * cap
    d = float(np.interp(q, _PK, _DK)) + float(np.interp(q, _PK, _NK)) * (1 - cap)
    dy = max(0.0, 1.0 - n - d)
    g = float(np.interp(q, _PK, _GK))
    dawn = 1.0 if q < 0.5 else 0.0
    return dy, d, n, g, dawn


def light(p, cap=1.0):
    """Outside light level 0 (night) .. 1 (day), for the sound gates."""
    dy, d, n, _, _ = day_weights(p, cap)
    return dy + 0.45 * d


# ---------------------------------------------------------------- seasons
SEASONS = ("MON", "OCT", "WIN", "BLOOM")


def _ease(x):
    x = np.clip(x, 0, 1)
    return 0.5 - 0.5 * np.cos(np.pi * x)


XF = {
    "glass": [("MON", "OCT", 43.5, 48.5), ("OCT", "WIN", 63.0, 69.0), ("WIN", "BLOOM", 102.5, 108.5)],
    "bed": [("MON", "OCT", 43.5, 48.5), ("OCT", "WIN", 74.5, 77.5), ("WIN", "BLOOM", 102.5, 108.5)],
    "room": [("MON", "OCT", 43.5, 48.5), ("OCT", "WIN", 74.0, 78.0), ("WIN", "BLOOM", 102.5, 108.5)],
}
YELLOW = (58.0, 64.0)          # the October tree yellows before it goes bare
LEAF_FALL = (60.0, 76.0)       # dry leaves past the glass (frames)


def season_w(region, f):
    w = {"MON": 1.0}
    for a, b, s, e in XF[region]:
        k = float(_ease((f - s) / (e - s)))
        if k > 0:
            w = {n: v * (1 - k) for n, v in w.items()}
            w[b] = w.get(b, 0.0) + k
    return {n: v for n, v in w.items() if v > 1e-4}


# ---------------------------------------------------------------- landmarks (for the sound and the report)
def landmarks():
    ff = np.arange(-9, 191, 0.05)
    pp = phase(ff)
    nights = [round(float(ff[i]), 2) for i in range(1, len(ff)) if np.floor(pp[i]) > np.floor(pp[i - 1])]
    suns = [round(float(ff[i]), 2) for i in range(1, len(ff)) if np.floor(pp[i] - 0.30) > np.floor(pp[i - 1] - 0.30)]
    return dict(nights_f=nights, sunrise_f=suns)


if __name__ == "__main__":
    for f in (-8, 0, 18, 24, 30, 31.4, 36, 41, 50, 59, 68, 77, 86, 95, 100, 106, 110, 120, 130, 166, 182):
        print(f, round(float(phase(f)), 3), round(float(speed(f)), 4), round(night_cap(f), 2))
    print(landmarks())
