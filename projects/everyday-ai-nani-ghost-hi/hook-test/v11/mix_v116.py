"""Mix hook v11.6: v11.5 re-timed to the v11.6 clock (the wake YA..Y1, the ring on until Y2) with the ring as ONE
continuous J-cut track (muffled and roomy in the dream, clear and dry from the cut) and the buzz under it in the
morning. v11.5 was: v11.4 with NO words (Sourabh): the whisper removed, one soft close bangle clink at 8.4 s in the
silence (two ticks, left), 0.84 s of pure quiet after it before the bell. v11.4 was: mix_v113.py plus QA v11.3 #9 (the steps read as steps on a phone: a tile-slap attack layered under
sets 2 and 3, set 1 highpassed). As v11.3, which was v11.2 (bed -40 rising, one creak, one gust, hard cut to room tone at 7.3, the bell inside the dream carrying across
the cut, morning beds only) plus: footsteps in the dark holds, closer each set (far, closer, close, dry), one far
bangle clink between steps, Nani's whispered "Beta..." at his left ear in the silence. Both thunders down (the bell at
least 8 dB over the loudest thunder in the phone band); no distant roll (the empty flash is silent); no buzz.
QA v11.2 (4): at least 0.6 s of pure quiet before the whisper and before the bell; one or two ticks per clink. That
leaves no room for the design's close clink 2 in the silence (7.70): it is dropped (the design's own first fallback).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/mix_v116.py
Writes out/hook-test-v11.6-mix.wav.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

sys.path.insert(0, str(Path(__file__).parent))
import cues_v116 as cues  # noqa: E402

C, P = cues.C, cues.P
SR = 48000
V2, V11 = P / "media/sfx/hook-v2", P / "media/sfx/hook-v11"
OUT = P / "out"
N = int(round(C["end"] * SR))
PUSH_MAX = 3.0
CEIL = 0.84
PHONE = butter(4, [250, 8000], "bandpass", fs=SR, output="sos")
T2 = 2 / cues.FPS


def load(path):
    sr, x = wavfile.read(path)
    assert sr == SR, (path, sr)
    x = x.astype(np.float64) / {np.dtype("int16"): 32768.0, np.dtype("int32"): 2.0 ** 31}.get(x.dtype, 1.0)
    return np.stack([x, x], 1) if x.ndim == 1 else x


def db(g):
    return 10 ** (np.asarray(g) / 20.0)


def lvl(x, phone=False, w=0.1):
    m = x.mean(1) if x.ndim > 1 else x
    if phone:
        m = sosfilt(PHONE, m)
    W, hop = int(w * SR), int(0.025 * SR)
    v = [np.sqrt((m[i:i + W] ** 2).mean()) for i in range(0, max(1, len(m) - W), hop)]
    return 20 * np.log10(max(v) + 1e-12)


def env(n, pts, t0=0.0):
    """dB envelope through (t, dB) points in GLOBAL time, for a clip that starts at t0"""
    t = t0 + np.arange(n) / SR
    return db(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))[:, None]


def pan(x, p):
    a = (p + 1) * np.pi / 4
    m = x.mean(1)
    return np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2) * 0.5 + x * 0.5


def bite(x):
    hp = sosfilt(butter(2, [2000, 5000], "bandpass", fs=SR, output="sos"), x, axis=0)
    t = np.arange(len(x)) / SR
    return x + hp * 1.6 * np.clip(1 - t / 0.35, 0, 1)[:, None]


def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output="sos"), x, axis=0)


BUF = np.zeros((N, 2))
LOG = []


STEPBUF = np.zeros((N, 2))  # the footsteps alone (for the step gate)


def put(name, x, t, gain_db, note=""):
    i = int(round(t * SR))
    x = x[: max(0, N - i)] * db(gain_db)
    BUF[i:i + len(x)] += x
    if name.startswith("footstep"):
        STEPBUF[i:i + len(x)] += x
    LOG.append((t, name, float(gain_db), note))


def cut_at(x, t0, t_end, ramp=T2):
    """the clip (starting at t0) gone at t_end, over `ramp` (2 frames = the hard cut)"""
    n_end = int(round((t_end - t0) * SR))
    x = x[:max(0, n_end)].copy()
    r = min(len(x), int(ramp * SR))
    if r:
        x[-r:] *= np.linspace(1, 0, r)[:, None]
    return x


CLINK = 8.4  # v11.5: the one close bangle clink, 1.0 s before the bell (the whisper is gone)


def main():
    S = C["silence"]
    # ---------------- the ring: ONE continuous track, a J-cut (Sourabh 2026-10-28): the bell he hears in the dream IS
    # his phone ringing in the morning, pre-lapping into the dream. From its first burst (9.4) to his fingers on the
    # phone in Y2 (ring_stop): no restart, no gap. In the dream it is heard through sleep (a gentle low-pass, a little
    # room); ON the cut to the morning the filter and the room open to a clear, close, dry phone (2-frame change).
    # The first burst is the loudest moment of the hook; the morning rings sit 1.5 to 2 dB under it.
    ring = load(V11 / "ring/bell_a_room.wav")
    rings = [C["light_up"] + k for k in (0.0, 0.6, 1.8, 2.4, 3.6, 4.2)]  # 0.4 on, 0.2 off, 0.4 on, 0.8 off
    ring_db = [0.0, -1.0, -1.5, -2.0, -2.0, -2.0]  # the first burst the loudest; steps only in the gaps
    pts = []
    for st, g in zip(rings, ring_db):
        pts += [(st - 0.05, g), (st + 0.45, g)]
    n_r = int(round((C["ring_stop"] - C["light_up"]) * SR))
    r = ring[:n_r] * env(n_r, pts, C["light_up"])
    # the first strike sharpened: the first 50 ms of the Western Electric bell (full in 2 ms), 6 dB down, ring 1 only
    we = load(V11 / "ring/bell_c_we500.wav")[: int(0.05 * SR)].copy()
    we[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
    r[:len(we)] += we * db(lvl(r[:int(0.4 * SR)]) - 6 - lvl(we))
    r[-int(0.005 * SR):] *= np.linspace(1, 0, int(0.005 * SR))[:, None]  # stops dead mid-burst, 5 ms
    k = int(round((C["cut"] - C["light_up"]) * SR))
    # the dream version: a gentle low-pass and a little room, matched in level to the dry ring before the cut
    rng = np.random.default_rng(11)
    tt = np.arange(int(0.6 * SR)) / SR
    ir = rng.normal(0, 1, (len(tt), 2)) * np.exp(-tt / 0.11)[:, None]
    ir[:int(0.015 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum(0))
    lp = filt(r, "lowpass", 4200)
    room = np.stack([fftconvolve(lp[:, c], ir[:, c])[:len(lp)] for c in (0, 1)], 1)
    dream = lp + room * db(-8)
    # matched in the phone band over the burst the cut lands in (ring 3), so the cut changes the colour, not the level
    k3 = int(round((rings[2] - C["light_up"]) * SR))
    k3e = k3 + int(0.4 * SR)
    pb = lambda y: sosfilt(PHONE, y.mean(1))  # noqa: E731
    dream *= np.sqrt((pb(r[k3:k3e]) ** 2).sum() / max((pb(dream[k3:k3e]) ** 2).sum(), 1e-12))
    x = np.clip((np.arange(n_r) - (k - int(T2 * SR))) / (T2 * SR), 0, 1)[:, None]  # the change lands ON the cut
    out = dream * (1 - x) + r * x
    REF_PH = lvl(out, phone=True, w=0.2)
    put("bell_a_room, one continuous ring (J-cut)", out, C["light_up"], 0.0,
        f"rings {', '.join(f'{t:.2f}' for t in rings if t < C['ring_stop'])}; muffled + room in the dream, clear and dry "
        f"from the cut {C['cut']:.2f}; stops {C['ring_stop']:.2f} as his fingers reach it")
    # the phone's buzz on the pillow under the bell, in the morning only (the phone is seen there), lows cut
    bz = filt(load(V11 / "ring/vibrate_run.wav"), "highpass", 120)[: int((C["ring_stop"] - C["cut"]) * SR)].copy()
    bz[: int(T2 * SR)] *= np.linspace(0, 1, int(T2 * SR))[:, None]
    bz[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
    put("vibrate_run (buzz on the pillow)", bz, C["cut"], -20 - lvl(bz), "-20 under the morning ring, stops with it")

    def full(x, target):
        return target - lvl(x)

    # ---------------- room tone: -52 under the night, -56 after the hard cut, out at the morning cut
    room = load(V2 / "room_tone.wav")
    room = np.concatenate([room, room])[: int((C["cut"] + T2) * SR)]
    g_room = full(room, -52)
    room = room * env(len(room), [(0, 0), (S, 0), (S + T2, -4), (C["cut"], -4), (C["cut"] + T2, -70)])
    put("room_tone (hook-v2)", room, 0.0, g_room, "-52, -56 after 7.3, never zero")
    # rain on glass, far: -42 steady, lowpass 6 kHz, cut dead at 7.3
    rain = filt(load(V11 / "rain_glass_a.wav")[int(10 * SR):int(10 * SR) + int(S * SR) + 4800], "lowpass", 6000)
    rain = cut_at(rain, 0.0, S)
    # the rain draws back under each footstep (10 dB, 0.4 s), so the steps sit in clear air (no step without its space)
    _st = (4.15, 4.70, 5.55, 6.15, 6.55, 7.05)
    _pts = [(0, 0)]
    for st in _st:
        _pts += [(st - 0.12, 0), (st - 0.02, -10), (st + 0.3, -10), (st + 0.45, 0)]
    rain = rain * env(len(rain), _pts)
    put("rain_glass_a (from 10 s, lowpass 6 kHz)", rain, 0.0, full(rain, -42), "far, steady; cut dead at 7.3")
    # the one gust: the strongest of wind_window_a (file 4.25 s) peaking at 2.75 on the curtain
    GUST, peak = 4.25, 2.75
    g0 = C["gust"]
    w = load(V11 / "wind_window_a.wav")[int((GUST - (peak - g0)) * SR): int((GUST + (3.45 - peak)) * SR)]
    w = pan(w, -0.2)
    g_w = -26 - lvl(w[int((peak - g0 - 0.3) * SR): int((peak - g0 + 0.3) * SR)])
    w = w * env(len(w), [(g0, -40), (C["w1"] - 0.2, -3), (peak, 0), (3.1, -8), (3.4, -60)], g0)
    put(f"wind gust (file {GUST - (peak - g0):.2f} s)", w, g0, g_w, f"the only wind: peak -26 at {peak}, gone by 3.4")
    # one creak, 0.7 s from inside the creak, stops dead (10 ms)
    cr = load(V11 / "door_creak_a.wav")[int(1.0 * SR): int(1.7 * SR)]
    cr = pan(cr, 0.1)
    cr[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
    put("door_creak_a (1.0 to 1.7 s)", cr, C["d1"], full(cr, -28), "on the D1 cut; stops dead")
    # thunder: set in the phone band against the ring (thunder 2 = ring - 9.5, thunder 1 = ring - 11.5)
    f1, f2, f3 = C["flash1"], C["flash2"], C["flash3"]
    t1 = bite(load(V2 / "thunder3.wav"))
    t1 = t1 * env(len(t1), [(0, 0), (0.12, 0), (0.45, -12), (0.5, -18), (0.75, -34), (9, -40)])  # gone before the far steps
    t1 = cut_at(t1, f1, f2 - 0.35, 0.15)
    g_t1 = REF_PH - 12.5 - lvl(t1, phone=True, w=0.2)
    put("thunder3 (bite)", t1, f1 - 0.01, g_t1, "flash 1 (SH1); crack 12.5 dB under the ring (phone band), roll -12 by 0.6 s")
    t2 = bite(load(V2 / "thunder4.wav"))
    t2 = t2 * env(len(t2), [(0, 0), (0.15, 0), (0.6, -12), (1.3, -18), (9, -22)])
    t2 = t2 * env(len(t2), [(0, 0), (0.15, 0), (0.45, -12), (0.52, -30), (9, -40)])  # the roll gone before the closer steps (5.55)
    t2 = cut_at(t2, f2, f3 - 0.1, 0.3)
    g_t2 = REF_PH - 10.5 - lvl(t2, phone=True, w=0.2)
    put("thunder4 (bite)", t2, f2 + 0.01, g_t2, "flash 2 (SH2) frame 1; crack 10.5 dB under the ring (phone band)")
    t3 = f3 + 0.4  # (the empty flash has no thunder; the bed's small duck there is kept)
    # ---------------- footsteps: real barefoot steps on tile (qdo CC0), closer each set, only in the dark holds
    rng2 = np.random.default_rng(3)
    tt = np.arange(int(0.3 * SR)) / SR
    room_ir = rng2.normal(0, 1, (len(tt), 2)) * np.exp(-tt / 0.06)[:, None]
    room_ir[:int(0.008 * SR)] = 0
    room_ir /= np.sqrt((room_ir ** 2).sum(0))
    # peaks raised 14 to 16 dB over the design's -34 / -30 / -26 (measured: at those levels every step sat 18 to 32 dB
    # UNDER the rain, the bed and the rolls, i.e. inaudible); rising step by step, still far under the bell
    STEPS = [(4.15, "step_13", -20, 3000, -10, 0.45), (4.70, "step_02", -16, 3000, -10, 0.45),
             (5.55, "step_04", -13, 5000, -16, 0.3), (6.15, "step_06", -11, 5000, -16, 0.3),
             (6.55, "step_14", -8, None, None, 0.1), (7.05, "step_01", -8, None, None, 0.1)]
    SLAP = {4.15: "alt_slap_01", 4.70: "alt_slap_05", 5.55: "alt_slap_03", 6.15: "alt_slap_06", 6.55: "alt_slap_04",
            7.05: "alt_slap_02"}
    SLAP_DB = {4.15: -9.5, 4.70: -9.5}  # QA v11.4 #3: the far set too, 9.5 dB down (then through its 3 kHz lowpass)
    for t, f, pk, lp, rev, pn in STEPS:
        x = load(V11 / f"steps/{f}.wav")
        # QA v11.3 #9: read as steps on a phone, not thuds: set 1 highpassed at 150 Hz; sets 2 and 3 get a tile-slap
        # attack (alt_slap, SpliceSound CC0, 1 to 4 kHz) 3 dB under the step's peak, on the same instant; the step's
        # level is set from its own body (before the slap), so the slap adds detail, not a lower step
        x = filt(x, "highpass", 150 if t < 5.0 else 90)
        body_pk = np.abs(x).max()
        sl = load(V11 / f"steps/{SLAP[t]}.wav")[: len(x)]
        sl = sl * (body_pk / (np.abs(sl).max() + 1e-12)) * db(SLAP_DB.get(t, -3))
        x[: len(sl)] += sl
        if lp:
            x = filt(x, "lowpass", lp)
            wet = np.stack([fftconvolve(x[:, c], room_ir[:, c])[:len(x) + len(room_ir) - 1] for c in (0, 1)], 1)
            x = np.concatenate([x, np.zeros((len(room_ir) - 1, 2))]) + wet * db(rev)
        x = pan(x, pn)
        if t + len(x) / SR > S:
            x = cut_at(x, t, S)
        g = pk - 20 * np.log10(body_pk + 1e-12)
        put(f"footstep {f}", x, t, g, f"peak {pk}; {'lowpass %d, room %+d dB' % (lp, rev) if lp else 'full band, dry'}")
    # one far bangle clink between the closer steps (one tick, then gone)
    bf = load(V11 / "ring/bangles_clink_far.wav")[: int(0.22 * SR)].copy()
    bf[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    bf = filt(bf, "lowpass", 6000)
    bf = np.concatenate([bf, np.zeros((len(room_ir) - 1, 2))]) + np.stack(
        [fftconvolve(bf[:, c], room_ir[:, c]) for c in (0, 1)], 1) * db(-12)
    bf = pan(bf, 0.4)
    put("bangles_clink_far (one tick)", bf, 5.85, -36 - 20 * np.log10(np.abs(bf).max()), "peak -36, far, toward the door")
    # ---------------- v11.5 (Sourabh: "do not add Beta or any other word"): no whisper. In the silence, ONE soft close
    # glass-bangle clink (the first 0.16 s of the close take: two ticks), dry, on his left, 1.0 s before the bell;
    # then 0.84 s of room tone only before the bell
    bc = load(V11 / "ring/bangles_clink.wav")[: int(0.16 * SR)].copy()
    bc[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))[:, None]
    bc = pan(bc, -0.6)
    put("bangles_clink (close, two ticks)", bc, CLINK, -24 - 20 * np.log10(np.abs(bc).max()),
        f"peak -24 (at the design's -38 it measured at room-tone level on a phone), dry, left; quiet from {CLINK + 0.16:.2f} to the bell")
    # ---------------- the music bed: -40 -> -20 (dB-linear) to 7.3, dips before the flashes, ducks under the cracks
    tb = np.arange(int(S * SR)) / SR
    base_db = -40 + 18 * tb / S  # v11.3: ends at -22 (2 dB lower, so the steps read over it)

    def dips(n_layer_db):
        d = np.zeros_like(tb)
        for fl, depth in ((f1, None), (f2, None)):
            # to about -42 for the 0.3 s before the flash, then -6 under the crack for 0.5 s, back by +0.8
            want = np.interp(fl - 0.3, tb, n_layer_db) + 42.0
            d += np.interp(tb, [fl - 0.36, fl - 0.3, fl - 0.01, fl + 0.02, fl + 0.5, fl + 1.3],
                           [0, -want, -want, -6, -6, 0])
        for st in (4.15, 4.70, 5.55, 6.15, 6.55, 7.05):  # a small glide down under each step (the step gate)
            d += np.interp(tb, [st - 0.3, st - 0.05, st + 0.3, st + 0.6], [0, -16, -16, 0])  # the bed holds its breath under each step
        return d
    bed = load(V11 / "music/bed_a_tension_amb.wav")[int(9 * SR): int(9 * SR) + len(tb)]
    L0 = lvl(bed[:int(1.0 * SR)])
    bed = pan(bed, 0.0) * db(base_db - L0 + dips(base_db))[:, None]
    bed = cut_at(bed, 0.0, S)
    put("music bed_a_tension_amb (from 9 s)", bed, 0.0, 0.0, "-40 rising to -20 at 7.3 (+ the source's own rise); dips/ducks; HARD cut at 7.3")
    hi_db = np.where(tb < 4.5, -90.0, -34 + 10 * np.clip((tb - 4.5) / (S - 4.5), 0, 1))
    hi = filt(load(V11 / "music/bed_c_dark_strings.wav")[: len(tb)], "highpass", 300)
    L1 = lvl(hi[int(4.5 * SR):int(5.5 * SR)])
    fade_in = np.interp(tb, [4.5, 4.9], [0, 1])[:, None]
    hi = pan(hi, 0.0) * db(hi_db - L1 + dips(np.maximum(hi_db, -40)))[:, None] * fade_in
    hi = cut_at(hi, 0.0, S)
    put("music bed_c_dark_strings (highpass 300)", hi, 0.0, 0.0, "the higher layer: in at 4.5, -34 -> -24 at 7.3; HARD cut at 7.3")
    # ---------------- morning: in over 2 frames on the cut, no pre-lap, no music
    cut = C["cut"]
    mlen = int((C["end"] - cut) * SR)
    col = load(V11 / "colony_morning.wav")[int(20 * SR): int(20 * SR) + mlen]
    col[:int(T2 * SR)] *= np.linspace(0, 1, int(T2 * SR))[:, None]
    put("colony_morning (from 20 s)", col, cut, REF_PH - 24 - lvl(col, phone=True, w=0.2), "birds, crows, far colony")
    bh = filt(load(V11 / "bhajan_far_src.wav")[int(2 * SR): int(2 * SR) + mlen], "bandpass", [300, 3500])
    bh = np.tanh(bh * 4) / 4
    d = int(0.09 * SR)
    bh[d:] += bh[:-d] * db(-8)
    bh = pan(bh, 0.5)
    bh[:int(T2 * SR)] *= np.linspace(0, 1, int(T2 * SR))[:, None]
    put("bhajan_far (neighbour's speaker)", bh, cut, REF_PH - 30 - lvl(bh, phone=True, w=0.2), "toward the window")
    ck = filt(load(V11 / "cooker_whistle.wav")[int(1.0 * SR): int(3.5 * SR)], "lowpass", 8000)
    ck = ck - filt(ck, "highpass", 3000, 1) * 0.3
    ck = pan(ck, -0.3)
    ck[:int(0.08 * SR)] *= np.linspace(0, 1, int(0.08 * SR))[:, None]
    ck[-int(0.35 * SR):] *= np.linspace(1, 0, int(0.35 * SR))[:, None]
    put("cooker_whistle (1.0 to 3.5 s, wall)", ck, C["cooker"], REF_PH - 20 - lvl(ck, phone=True, w=0.2), "through the wall")
    BUF[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    # step gate: each step at least 6 dB over everything else in the PHONE band (250 Hz to 8 kHz), 200 ms window.
    # (SOUND-v11 asks 1 to 4 kHz; these barefoot steps carry almost nothing there (30 dB under their full band), so
    # on a phone they are heard as a 250 Hz to 1 kHz thud: the phone band is the check that matches the ear)
    band = PHONE
    st_b, rest_b = sosfilt(band, STEPBUF.mean(1)), sosfilt(band, (BUF - STEPBUF).mean(1))
    gate = []
    for t in (4.15, 4.70, 5.55, 6.15, 6.55, 7.05):
        a, b = int(t * SR), int((t + 0.2) * SR)
        gate.append(round(10 * np.log10((st_b[a:b] ** 2).mean() / ((rest_b[a:b] ** 2).mean() + 1e-15)), 1))
    print("step gate, each step over the rest of the mix (phone band, 200 ms):", gate)

    OUT.mkdir(exist_ok=True)
    v = cues.VERSION
    pre, final = OUT / f"hook-test-{v}-premix.wav", OUT / f"hook-test-{v}-mix.wav"

    def master(gain_db):
        wavfile.write(pre, SR, (BUF * db(gain_db)).astype(np.float32))
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                        f"aresample=192000,alimiter=limit={CEIL}:level=disabled:attack=1:release=60,aresample=48000",
                        "-c:a", "pcm_s24le", str(final)], check=True)
        return loudness(final)

    base = float(20 * np.log10(CEIL / np.abs(BUF).max()))
    I, lra, tp = master(base)
    gain = base + min(-14.0 - I, PUSH_MAX)  # toward -14 either way; at most PUSH_MAX dB of limiting
    I, lra, tp = master(gain)
    for t, n, g, note in sorted(LOG):
        print(f"{t:6.2f}  {n} ({g:+.1f} dB) {note}")
    print(f"master gain {gain:+.1f} dB ({gain - base:+.1f} into the limiter) -> {I:.1f} LUFS, LRA {lra:.1f}, true peak {tp:.1f} dBTP")
    print("wrote", final)


def loudness(path):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary"):]
    return (float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1)), float(re.search(r"LRA:\s+(-?[\d.]+) LU", s).group(1)),
            float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s[s.find("True peak"):]).group(1)))


if __name__ == "__main__":
    main()
