"""Reel 14 Darwaza r13 voice stems (SOUND-R13-BRIEF.md, 2026-12-08). r12 untouched.

Input: the r12 voice stem (sound/r12/stems/voice.wav: every final take on the r12 clock, at the r12 pre-glue gain).
1. New takes (NEW-TAKES.md): five lines are taken out of the stem and replaced by the r13 ElevenLabs takes, placed on the
   old onsets, inner pauses tightened, tempo and the old-Mummy pitch step done in one Rubber Band R3 pass (formants
   kept), level matched to the old line's active RMS.
2. Perspective (PERSPECTIVE.md): each listed line is cut out of the stem (30 ms raised-cosine edges, in silence) and put
   back through its chain: dry gain, low-pass, room (one synthetic IR per place) with pre-delay, pan; every one of
   these may move over the line (start value > end value between two ramp times). Lines not listed stay as r12.
   Phone lines stay as r12 (band-limited in their scene mixes).
3. Writes one voice stem per scene (stems/voice-s1.wav .. voice-s10.wav, stereo, r12 clock, same gain as r12) plus
   stems/voice-s4-phoneA.wav (his "Mummy! Pahunch gaya!" phone voice alone, so the r13 builder can drop it when the
   airport shot comes back with the direct line), and voices-r13.json.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r13/voices_r13.py
"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

sys.path.insert(0, "sound/r13")
from r13lib import phrases, rd  # noqa: E402
from f0_lines import f0_stats  # noqa: E402

SR = 48000
D = Path("sound/r13"); (D / "stems").mkdir(parents=True, exist_ok=True)
J12 = json.load(open("sound/r12/reel-r12.json"))
L = {l["line"]: l for l in J12["lines"]}
OFF = J12["offsets_r12"]


def db(g): return 10 ** (np.asarray(g, float) / 20)
def rdb(x): return 20 * np.log10(np.sqrt(np.mean(np.asarray(x) ** 2)) + 1e-12)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def active_db(x):
    m = np.asarray(x); m = m[np.abs(m) > 0.05 * np.abs(m).max()]
    return rdb(m)
def edge(n, f=0.03):
    g = np.ones(n); k = int(f * SR); u = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
    g[:k] = u; g[-k:] = u[::-1]
    return g
def make_ir(rt60, length, bright, seed, pre_ms):
    n = int(length * SR); t = np.arange(n) / SR
    ir = np.random.default_rng(seed).normal(0, 1, n) * np.exp(-6.91 * t / rt60)
    ir = lp(ir / np.sqrt(np.sum(ir ** 2)), bright, 2)
    return np.concatenate([np.zeros(int(pre_ms / 1000 * SR)), ir])


# one IR per place (same seeds every run)
IR = dict(
    hall=make_ir(0.6, 1.0, 6500, 131, 6),       # her hall / sitting room (tile, plaster)
    porch=make_ir(0.35, 0.6, 6000, 132, 8),     # the open front door and porch
    lane=make_ir(0.9, 1.4, 4200, 133, 24),      # the lane: house fronts across the road, a late slap
    office=make_ir(0.5, 0.8, 7000, 134, 7),     # glass office corridor
)

v = sf.read("sound/r12/stems/voice.wav", always_2d=True)[0]
N = len(v)
log = {"new_takes": {}, "perspective": {}}


# ---------------- 1. new takes ----------------
def rubber(x, semis, tempo):
    with tempfile.TemporaryDirectory() as td:
        a, b = Path(td) / "a.wav", Path(td) / "b.wav"
        sf.write(a, x, SR, subtype="FLOAT")
        subprocess.run(["rubberband", "-q", "-3", "-F", "-p", str(semis), "-T", str(tempo), str(a), str(b)], check=True)
        return sf.read(b)[0]


def tighten(x, gaps):
    """gaps: (gap_start, gap_end, new_len) in seconds of x: take (gap_end - gap_start - new_len) s out of the middle
    of each pause, joined with a 20 ms equal-power crossfade (in the pause)."""
    pieces, pos = [], 0
    for a, b, new in sorted(gaps):
        mid, cut = (a + b) / 2, (b - a) - new
        pieces.append(x[int(pos * SR):int((mid - cut / 2) * SR)]); pos = mid + cut / 2
    pieces.append(x[int(pos * SR):])
    k = int(0.02 * SR); u = np.linspace(0, np.pi / 2, k); y = pieces[0]
    for s_ in pieces[1:]:
        y = np.concatenate([y[:-k], y[-k:] * np.cos(u) + s_[:k] * np.sin(u), s_[k:]])
    return y


def first_onset(x):
    return phrases(x, rel=-45, gap=0.05)[0][0]


# key: (take wav, erase window r12 s, list of (place_at_r12, take_from, take_to, gaps), semis, tempo, ref line keys)
NEW = {
    "s5 mummy": dict(file="voice/beats/r13-s05-b/05-mummy-kaam-karo.wav", erase=(57.45, 62.30),
                     parts=[(57.60, 0.0, 9.0, [(2.12, 2.44, 0.22), (3.18, 3.70, 0.40)])], semis=0.0, tempo=1.027,
                     why="diction of 'Haan haan' (QA r11 #13): the laugh comes before the words; Mummy 55 (no age chain, as r12)"),
    "s8 m1-m3": dict(file="voice/beats/r13-s08-a/aged.wav", erase=(85.30, 89.50),
                     parts=[(85.40, 0.0, 0.92, []), (86.10, 0.92, 3.30, [(2.05, 2.36, 0.08)]), (87.78, 3.30, 9.0, [])],
                     part_tempo=[1.0, 1.06, 1.0], semis=-1.0, tempo=1.0,
                     why="diction of 'Mera Beta nahi dikha?' (QA r11 #13); the call 'Suno!' lower (#10); old-Mummy chain + 1 st"),
    "s9 beta": dict(file="voice/beats/r13-s09b2-b/09-beta-two-minute.wav", erase=(94.40, 96.58),
                    parts=[(94.50, 0.0, 9.0, [])], semis=0.0, tempo=1.06,
                    why="Beta at 45 lower and a little weary (QA r11 #11: 242 > ~175 Hz), casual and fast"),
    "s9 mummy": dict(file="voice/beats/r13-s09m-b/aged.wav", erase=(96.70, 99.45),
                     parts=[(96.82, 0.0, 2.75, [])], semis=-1.5, tempo=1.012,
                     why="the first sentence only (her shot): an old woman's happy voice (QA r11 #10: 304 Hz > ~255)"),
    "s10 mummy-aa-gaya": dict(file="voice/beats/r13-s10-a/aged.wav", erase=(117.20, 119.95),
                              parts=[(117.36, 0.0, 9.0, [(0.68, 0.93, 0.15)])], semis=-1.5, tempo=1.045,
                              why="the highest Mummy line (QA r11 #10: 347 Hz > ~285), the old-Mummy cue take + 1.5 st"),
}
for key, s in NEW.items():
    a, b = s["erase"]; ia, ib = int(a * SR), int(b * SR)
    old = v[ia:ib].mean(1); old_db = active_db(old)
    old_ph = phrases(old, rel=-45, gap=0.05)
    x = rd(s["file"])
    placed = []
    for i, (at, f0_, f1_, gaps) in enumerate(s["parts"]):
        seg = x[int(f0_ * SR):int(min(f1_, len(x) / SR) * SR)]
        if gaps:
            seg = tighten(seg, [(g0 - f0_, g1 - f0_, n) for g0, g1, n in gaps])
        tempo = s["tempo"] * (s.get("part_tempo", [1.0] * 9)[i])
        seg = rubber(seg, s["semis"], tempo)
        on = first_onset(seg); seg = seg[max(0, int((on - 0.06) * SR)):]
        k = int(0.015 * SR); seg[:k] *= np.linspace(0, 1, k)
        placed.append((at - 0.06, seg))
    # level: match the new line's active RMS to the old line's
    tmp = np.zeros(ib - ia)
    for at, seg in placed:
        i0 = int((at - a) * SR); n = min(len(seg), len(tmp) - i0); tmp[i0:i0 + n] += seg[:n]
    g = old_db - active_db(tmp)
    # out with the old (fades at the erase edges sit in pauses), in with the new (mono, centre)
    v[ia:ib] *= (1 - edge(ib - ia, 0.02))[:, None]
    tmp = tmp * db(g)
    nz = np.where(np.abs(tmp) > 1e-5)[0]
    end_new = a + nz[-1] / SR
    v[ia:ib] += np.stack([tmp, tmp], 1) * edge(ib - ia, 0.02)[:, None]
    new_ph = phrases(tmp, rel=-45, gap=0.05)
    old_len = old_ph[-1][1] - old_ph[0][0]; new_len = new_ph[-1][1] - new_ph[0][0]
    log["new_takes"][key] = dict(file=s["file"], why=s["why"], semis_extra=s["semis"], tempo=s["tempo"],
                                 old_speech=[round(a + old_ph[0][0], 2), round(a + old_ph[-1][1], 2)],
                                 new_speech=[round(a + new_ph[0][0], 2), round(a + new_ph[-1][1], 2)],
                                 old_len_s=round(old_len, 2), new_len_s=round(new_len, 2),
                                 len_change_pct=round(100 * (new_len / old_len - 1), 1),
                                 f0_old=f0_stats(old, SR), f0_new=f0_stats(tmp, SR), gain_db=round(float(g), 1))
    print(key, log["new_takes"][key])

# the new line times (for the perspective windows and the json)
T = {k: dict(at=l["at"], end=l["end"]) for k, l in L.items()}
for key, nk in (("s5 mummy", "s5 mummy"), ("s9 beta", "s9 beta"), ("s9 mummy", "s9 mummy"),
                ("s10 mummy-aa-gaya", "s10 mummy-aa-gaya")):
    T[nk] = dict(at=log["new_takes"][key]["new_speech"][0] - 0.05, end=log["new_takes"][key]["new_speech"][1] + 0.1)
e8 = log["new_takes"]["s8 m1-m3"]["new_speech"][1]
T["s8 m1"] = dict(at=85.40, end=86.00)                               # the three placements (NEW["s8 m1-m3"])
T["s8 m2"] = dict(at=86.10, end=87.66)
T["s8 m3"] = dict(at=87.78, end=round(e8, 2))
s8p = [[85.40, 86.00], [86.10, 87.66], [87.78, round(e8, 2)]]
log["s8_phrases_r13"] = s8p

# ---------------- 2. perspective ----------------
# per line: g = dry gain dB (start, end); lp = low-pass Hz (start, end) or None; room = IR; w = wet dB vs the line's
# 0 dB (start, end); pan (start, end); ramp = (t0, t1) as fractions of the line where the moves happen.
P = {
    "s3 LA": dict(g=(0, -3), lp=(14000, 8000), room="porch", w=(-19, -15), pan=(0, 0.1), ramp=(0.35, 1.0)),
    "s3 L1": dict(g=(0, 0), lp=None, room="porch", w=(-20, -20), pan=(0, 0), ramp=(0, 1)),
    "s3 LB": dict(g=(0, -3.5), lp=(14000, 7500), room="lane", w=(-20, -15), pan=(0, 0.1), ramp=(0.4, 1.0)),
    "s3 L3": dict(g=(0, 0), lp=None, room="lane", w=(-16, -16), pan=(0, 0), ramp=(0, 1)),
    "s3 L4a": dict(g=(-2, -3), lp=(11000, 9000), room="lane", w=(-15, -14), pan=(0, 0), ramp=(0, 1)),
    "s3 L4b": dict(g=(-3, -6.5), lp=(9000, 5000), room="lane", w=(-12, -10.5), pan=(0, -0.2), ramp=(0.0, 1.0)),
    "s5 mummy": dict(g=(0, 0), lp=None, room="hall", w=(-20, -20), pan=(0, 0), ramp=(0, 1)),
    "s7 beta": dict(g=(-2, -2), lp=None, room="hall", w=(-15, -15), pan=(0, 0), ramp=(0, 1)),
    "s7 ungli": dict(g=(0, 0), lp=None, room="hall", w=(-23, -23), pan=(0, 0), ramp=(0, 1)),
    "s8 m1": dict(g=(0, 0), lp=None, room="lane", w=(-15, -15), pan=(0, 0), ramp=(0, 1)),
    "s8 m2": dict(g=(-3.5, -3.5), lp=(8000, 8000), room="lane", w=(-12, -12), pan=(-0.15, -0.15), ramp=(0, 1)),
    "s8 m3": dict(g=(0, 0), lp=None, room="lane", w=(-16, -16), pan=(0, 0), ramp=(0, 1)),
    "s8 boy": dict(g=(-1.5, -4), lp=(12000, 8000), room="lane", w=(-14, -12), pan=(0, 0.15), ramp=(0.6, 1.0)),
    "s9 beta": dict(g=(1.5, 1.5), lp=None, room="office", w=(-20, -20), pan=(0, 0), ramp=(0, 1)),
    "s9 mummy": dict(g=(0, 0), lp=None, room="hall", w=(-20, -20), pan=(0, 0), ramp=(0, 1)),
    "s9 beta2": dict(g=(0, 0), lp=None, room="office", w=(-22, -22), pan=(0, 0), ramp=(0, 1)),
    "s10 mummy-aa-gaya": dict(g=(0, 0), lp=None, room="hall", w=(-17, -17), pan=(0, 0), ramp=(0, 1)),
    "s10 mummy-itna-sa": dict(g=(-1, -1), lp=None, room="porch", w=(-17, -17), pan=(0, 0), ramp=(0, 1)),
    "s10 beta-crying": dict(g=(-1.5, -1.5), lp=(11000, 11000), room="porch", w=(-17, -17), pan=(0, 0), ramp=(0, 1)),
}
outs = {}                                                            # line -> (start sample, stereo processed)
v0 = v.copy()
order = sorted(T, key=lambda k: T[k]["at"])
WIN = {}
for i, k in enumerate(order):
    a, b = T[k]["at"] - 0.06, T[k]["end"] + 0.12
    if i and T[order[i - 1]]["end"] + 0.12 > a:                     # meets the line before: split the gap
        mid = (T[order[i - 1]]["end"] + T[k]["at"]) / 2; a = mid - 0.015
    if i + 1 < len(order) and T[order[i + 1]]["at"] - 0.06 < b:
        mid = (T[k]["end"] + T[order[i + 1]]["at"]) / 2; b = mid + 0.015
    WIN[k] = (a, b)
for key, p in P.items():
    a, b = WIN[key]
    ia, ib = int(a * SR), int(b * SR); n = ib - ia
    m = v0[ia:ib].mean(1) * 1.0
    gm = edge(n, 0.03); m = m * gm
    tt = np.linspace(0, 1, n)
    r0, r1 = p["ramp"]; w = np.clip((tt - r0) / max(r1 - r0, 1e-6), 0, 1); w = 0.5 - 0.5 * np.cos(np.pi * w)
    if p["lp"]:
        ya, yb = lp(m, p["lp"][0], 2), lp(m, p["lp"][1], 2)
        y = ya * (1 - w) + yb * w
    else:
        y = m
    gd = db(p["g"][0] + (p["g"][1] - p["g"][0]) * w)
    gw = db(p["w"][0] + (p["w"][1] - p["w"][0]) * w)
    dry = y * gd
    wet = fftconvolve(y * gw, IR[p["room"]])                      # the tail rings past the window
    pan = p["pan"][0] + (p["pan"][1] - p["pan"][0]) * w
    ang = (pan + 1) * np.pi / 4
    L_ = np.zeros(len(wet)); R_ = np.zeros(len(wet))
    L_[:n] += dry * np.cos(ang) * np.sqrt(2); R_[:n] += dry * np.sin(ang) * np.sqrt(2)
    L_ += wet; R_ += wet                                             # the room centred (same law as a centred dry)
    before = active_db(v0[ia:ib].mean(1))
    v[ia:ib] -= v0[ia:ib] * gm[:, None]                            # the old line out
    outs[key] = (ia, np.stack([L_, R_], 1))
    after = active_db((np.stack([L_, R_], 1)[:n]).mean(1))
    log["perspective"][key] = dict(at=round(a, 3), end=round(b, 3), **{k: v_ for k, v_ in p.items()},
                                   active_db_before=round(before, 1), active_db_after=round(after, 1))

# ---------------- 3. one stem per scene ----------------
EDGES = [("s1", 0.0), ("s2", OFF["s2"]), ("s3", OFF["s3"]), ("s4", OFF["s4_dip"]), ("s5", OFF["s5"]),
         ("s6", OFF["s6"]), ("s7", OFF["s7"]), ("s8", OFF["s8"]), ("s9", OFF["s9"]), ("s10", OFF["s10"]), ("end", 1e9)]
def scene_of(t):
    for (k, a), (_, b) in zip(EDGES[:-1], EDGES[1:]):
        if a <= t < b:
            return k
stems = {k: np.zeros((N, 2)) for k, _ in EDGES[:-1]}
for (k, a), (_, b) in zip(EDGES[:-1], EDGES[1:]):
    i0, i1 = int(a * SR), min(N, int(b * SR))
    stems[k][i0:i1] += v[i0:i1]
for key, (ia, y) in outs.items():
    k = scene_of(ia / SR + 0.1); n = min(len(y), N - ia)
    stems[k][ia:ia + n] += y[:n]
# s4 A (phone) on its own file: the builder drops it when the airport shot (with the direct line) comes back
a4, b4 = L["s4 A"]["at"] - 0.05, L["s4 A"]["end"] + 0.1
i0, i1 = int(a4 * SR), int(b4 * SR); g4 = edge(i1 - i0, 0.02)[:, None]
phoneA = np.zeros((N, 2)); phoneA[i0:i1] = stems["s4"][i0:i1] * g4; stems["s4"][i0:i1] -= phoneA[i0:i1]
for k, x in stems.items():
    sf.write(D / f"stems/voice-{k}.wav", x.astype(np.float32), SR, subtype="FLOAT")
sf.write(D / "stems/voice-s4-phoneA.wav", phoneA.astype(np.float32), SR, subtype="FLOAT")

# line clock for r13 (new takes moved some onsets)
lines = []
for l in J12["lines"]:
    r = dict(line=l["line"], text=l["text"], at=round(T[l["line"]]["at"], 3), end=round(T[l["line"]]["end"], 3))
    lines.append(r)
json.dump(dict(version="r13 voice stems (SOUND-R13-BRIEF.md)", clock="r12", length_s=round(N / SR, 3),
               stems=[f"stems/voice-{k}.wav" for k in stems] + ["stems/voice-s4-phoneA.wav"],
               irs={"hall": "RT60 0.6 s, 6.5 kHz, pre 6 ms", "porch": "RT60 0.35 s, 6 kHz, pre 8 ms",
                    "lane": "RT60 0.9 s, 4.2 kHz, pre 24 ms", "office": "RT60 0.5 s, 7 kHz, pre 7 ms"},
               lines=lines, **log), open(D / "voices-r13.json", "w"), indent=1)
print("wrote", len(stems) + 1, "stems")
