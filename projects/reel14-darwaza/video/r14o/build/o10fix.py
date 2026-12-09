"""r14o scene 10 fixes, on top of r14n's n10fix (which sits on r14m's s10fix and the r14l chain). Keyed to r14m frames
(r14n = r14m - 212 from r14m 3084 on, r14m - 191 in [2875, 3063)).

  1  his crying close (TS_D, r14m [3504, 3528), r14n [3292, 3316)): camera only. The same S10-10b drawings at
     z 1.00 > 1.02 (was 1.10 > 1.12): whole head and hair inside the frame with headroom, face about 45 % of the width
     (his own "pehchaana nahi" shot uses this plate at 1.0).
  2  her mouths re-charted on stems-r14n-voice.wav (per-frame level + spectrum: nasal/labial murmur, sibilants, open
     vowels), picture 1 frame ahead, no shape held over 4 frames while she talks, mouth still in silence:
       - "Aur aap ghanti aise mat bajaya kijiye... Mujhe laga woh aa gaya." (s10-12, r14n [3360, 3508)): the old chart
         sat about 4 frames late in the middle (closed on the s of "aise" and on the open a of "mat") and held mid for
         up to 12 frames; the small round O drawing (off-model pucker) is no longer used here.
       - "Ji... aap kaun?" (s10-9, r14n [2958, 3063)): the chain's flap opened wide on the hum and the long "Jiii"
         (a close vowel) and on the final n; now closed on the hum, mid on "Jiii", open on "aa" and "kau", closed on p.
       - "Mera Beta aa gaya!" (chair r3, r14n [2819, 2848)): open through the quiet dip before "aa"; re-timed.
  3  last picture: r14m's small sob (base <> heave17, 4 frames, r14m timing) instead of n10's big heave; n10's slow
     pull-back, the shoes and the fade stay.
  4  hand off the bell insert: the watch is painted out of the drawings (bare right wrist, mustard cuff under the coat
     sleeve, as in the bell POV); raws in video/r14o/art/n10raw (n10's raws + the 4 fixed insert drawings).
"""
from pathlib import Path

import numpy as np
import scipy.ndimage as nd

import n10fix
import s10fix
from s10fix import feather, paste

PRJ = Path("/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza")
n10fix.RAW = PRJ / "video/r14o/art/n10raw"
LOG = {}
CURM = n10fix.CURM


def lead(sound, lead_frames=1):
    """sound-frame chart {f: shape} -> picture chart (picture shows the shape of sound frame f + lead)"""
    return {f - lead_frames: s for f, s in sound.items()}


def chart(spec):
    d = {}
    for a, b, s in spec:                       # inclusive ranges
        for f in range(a, b + 1):
            d[f] = s
    return d


# ------------------------------------------------------------------ 2a: "Aur aap ghanti..." (r14n sound frames)
S12 = chart([
    (3360, 3364, "C"), (3365, 3365, "M"),
    (3366, 3367, "A"), (3368, 3370, "M"),                          # Au-r
    (3371, 3374, "A"), (3375, 3375, "C"),                          # aa | p
    (3376, 3378, "M"), (3379, 3380, "C"),                          # ghan | t
    (3381, 3382, "M"), (3383, 3384, "A"), (3385, 3388, "M"),       # ti
    (3389, 3389, "C"),
    (3390, 3390, "M"), (3391, 3392, "A"), (3393, 3393, "M"),       # ai-
    (3394, 3396, "A"), (3397, 3399, "M"),                          # -i | s (teeth)
    (3400, 3400, "M"), (3401, 3402, "A"),                          # -e
    (3403, 3405, "C"),                                             # m
    (3406, 3407, "A"), (3408, 3408, "M"), (3409, 3411, "C"),       # a | t | b
    (3412, 3412, "M"), (3413, 3414, "A"), (3415, 3416, "M"),       # a | j
    (3417, 3419, "A"), (3420, 3420, "M"), (3421, 3423, "A"),       # aa | y | a
    (3424, 3424, "M"), (3425, 3425, "C"), (3426, 3426, "M"),       # k
    (3427, 3429, "M"), (3430, 3431, "C"), (3432, 3433, "M"),       # ki | j
    (3434, 3435, "A"), (3436, 3438, "M"),                          # -ye
    (3439, 3453, "C"),                                             # pause (the gaze drop)
    (3454, 3454, "C"), (3455, 3458, "M"),                          # M | u
    (3459, 3460, "C"), (3461, 3462, "M"),                          # jh | e
    (3463, 3463, "A"), (3464, 3466, "M"), (3467, 3467, "A"),       # la
    (3468, 3469, "C"),                                             # g
    (3470, 3473, "A"), (3474, 3476, "M"),                          # a | woh
    (3477, 3480, "A"), (3481, 3481, "M"), (3482, 3484, "A"),       # aa
    (3485, 3486, "M"), (3487, 3488, "C"), (3489, 3489, "M"),       # g
    (3490, 3492, "A"), (3493, 3496, "M"), (3497, 3508, "C"),       # -aya, fading
])
CHART12_N = lead(S12)                       # r14n picture frames
NEW12 = {f + 224: s for f, s in CHART12_N.items() if 3360 <= f < 3508}   # r14l keys (s10fix's clock)

# ------------------------------------------------------------------ 2b: "Ji... aap kaun?" (r14n sound frames)
S9 = chart([
    (2958, 2976, "C"),                                             # silence, the hum (lips shut)
    (2977, 2983, "M"),                                             # J
    (2984, 2985, "A"), (2986, 2995, "M"), (2996, 3012, "C"),       # Jiii... fading | pause
    (3013, 3013, "M"), (3014, 3018, "A"), (3019, 3023, "C"),       # aa | p
    (3024, 3024, "M"), (3025, 3027, "A"), (3028, 3029, "O"),       # k | au | u
    (3030, 3032, "M"), (3033, 3063, "C"),                          # n | silence
])
CHART9_M = {f + 212: s for f, s in lead(S9).items() if 2958 <= f < 3063}   # r14m keys
K9 = (2958 + 212, 3063 + 212)

# ------------------------------------------------------------------ 2c: chair "aa gaya!" (r14m keys = r14n + 191)
SCH = chart([(2819, 2822, "M"), (2823, 2828, "A"), (2829, 2830, "M"), (2831, 2833, "A"), (2834, 2834, "M"),
             (2835, 2840, "A"), (2841, 2848, "M")])
CHAIR_M_NEW = {f + 191: s for f, s in lead(SCH).items() if 2819 <= f < 2848}

# ------------------------------------------------------------------ 1: his close, camera only
TS_D = n10fix.TS_D
Z_D = (1.00, 0.02)
ANC_D = (0.5, 0.32)

C = {}


def mouth9_parts():
    if "m9" not in C:
        P = n10fix.parts_b()
        base = P["base"]
        u = np.zeros(base.shape[:2], bool)
        for st, (img, m) in P["mouth"].items():
            u |= m > 0.05
        U = feather(nd.binary_dilation(u, iterations=2), 1, 1.5)
        st = {"C": base}
        for k, (img, m) in P["mouth"].items():
            st[k] = paste(base, img, m)
        C["m9"] = (st, U)
    return C["m9"]


def install(L):
    R10 = L.R10
    R12 = L.R13.R12
    # 3: r14m's sob back (n10fix.install cleared it); n10's big heave off
    s10fix.HEAVE17.clear()
    for a in (4105, 4113, 4121, 4141, 4163, 4185, 4207):
        s10fix.HEAVE17.update(range(a, a + 4))
    n10fix.HEAVE.clear()
    # 2a
    for f in range(3584, 3732):
        s10fix.CHART12.pop(f, None)
    s10fix.CHART12.update(NEW12)
    # 2c
    n10fix.CHAIR_M.clear()
    n10fix.CHAIR_M.update(CHAIR_M_NEW)
    # 2b: her mouth over the chain's flap on s10-9
    prev = R10.plate10

    def plate10_o(nm, k):
        p = prev(nm, k)
        fm = CURM[0]
        if fm is not None and nm == "s10-9" and K9[0] <= fm < K9[1]:
            st, U = mouth9_parts()
            s = CHART9_M.get(fm, "C")
            LOG[fm] = f"kaun mouth {s}"
            return paste(p, st[s], U)
        return p

    R10.plate10 = plate10_o
    # 1
    _view = R10.view

    def view_o(arr, z, anc, tag):
        fm = CURM[0]
        if fm is not None and TS_D[0] <= fm < TS_D[1] and tag == "s10-11":
            u = (fm - TS_D[0]) / (TS_D[1] - TS_D[0])
            return R12._vsh(R12.layers("s10-10", n10fix.plate_d(fm)), Z_D[0] + Z_D[1] * u, ANC_D, "s10-10")
        return _view(arr, z, anc, tag)

    R10.view = view_o
