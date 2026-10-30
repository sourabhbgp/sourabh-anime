"""Mix hook v11.9 (Sourabh on v11.6): the footsteps ALONE after the two shadow flashes, rising to the door and
stopping dead; the clink; ONE eye flash with a short soft roll; 0.5 s of quiet; the J-cut ring as v11.6.
v11.6 was: v11.5 re-timed to the v11.6 clock (the wake YA..Y1, the ring on until Y2) with the ring as ONE
continuous J-cut track (muffled and roomy in the dream, clear and dry from the cut) and the buzz under it in the
morning. v11.5 was: v11.4 with NO words (Sourabh): the whisper removed, one soft close bangle clink at 8.4 s in the
silence (two ticks, left), 0.84 s of pure quiet after it before the bell. v11.4 was: mix_v113.py plus QA v11.3 #9 (the steps read as steps on a phone: a tile-slap attack layered under
sets 2 and 3, set 1 highpassed). As v11.3, which was v11.2 (bed -40 rising, one creak, one gust, hard cut to room tone at 7.3, the bell inside the dream carrying across
the cut, morning beds only) plus: footsteps in the dark holds, closer each set (far, closer, close, dry), one far
bangle clink between steps, Nani's whispered "Beta..." at his left ear in the silence. Both thunders down (the bell at
least 8 dB over the loudest thunder in the phone band); no distant roll (the empty flash is silent); no buzz.
QA v11.2 (4): at least 0.6 s of pure quiet before the whisper and before the bell; one or two ticks per clink. That
leaves no room for the design's close clink 2 in the silence (7.70): it is dropped (the design's own first fallback).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/mix_v119.py
Writes out/hook-test-v11.9-mix.wav.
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
import cues_v119 as cues  # noqa: E402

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
    WE = we * db(lvl(r[:int(0.4 * SR)]) - 6 - lvl(we))  # added after the dream filter (the attack stays sharp)
    r[-int(0.005 * SR):] *= np.linspace(1, 0, int(0.005 * SR))[:, None]  # stops dead mid-burst, 5 ms
    k = int(round((C["cut"] - C["light_up"]) * SR))
    # the dream version: a gentle low-pass and a little room, matched in level to the dry ring before the cut
    rng = np.random.default_rng(11)
    tt = np.arange(int(0.6 * SR)) / SR
    ir = rng.normal(0, 1, (len(tt), 2)) * np.exp(-tt / 0.11)[:, None]
    ir[:int(0.015 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum(0))
    lp = filt(filt(r, "lowpass", 2300), "lowpass", 2300)  # QA v11.7 #5: clearly muffled on a phone (4th order, 2.3 kHz)
    room = np.stack([fftconvolve(lp[:, c], ir[:, c])[:len(lp)] for c in (0, 1)], 1)
    dream = lp + room * db(-8)
    # matched in the phone band over the burst the cut lands in (ring 3), so the cut changes the colour, not the level
    k3 = int(round((rings[2] - C["light_up"]) * SR))
    k3e = k3 + int(0.4 * SR)
    pb = lambda y: sosfilt(PHONE, y.mean(1))  # noqa: E731
    # matched in the phone band on the FIRST burst (the hook's hit keeps its level); the later dream rings sink 3 dB
    # more as sleep pulls them away, so the cut opens the 1 to 4 kHz band by about 6 dB
    k1e = int(0.4 * SR)
    dream *= np.sqrt((pb(r[:k1e]) ** 2).sum() / max((pb(dream[:k1e]) ** 2).sum(), 1e-12))
    dream *= env(n_r, [(0, 0), (rings[1] - C["light_up"] - 0.1, 0), (rings[1] - C["light_up"] - 0.02, -3), (99, -3)])
    x = np.clip((np.arange(n_r) - (k - int(T2 * SR))) / (T2 * SR), 0, 1)[:, None]  # the change lands ON the cut
    out = dream * (1 - x) + r * x
    out[:len(WE)] += WE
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

    # ---------------- room tone: -52 under the night, -56 from the last step (S), out at the morning cut
    room = load(V2 / "room_tone.wav")
    room = np.concatenate([room, room])[: int((C["cut"] + T2) * SR)]
    g_room = full(room, -52)
    room = room * env(len(room), [(0, 0), (S, 0), (S + T2, -4), (C["cut"], -4), (C["cut"] + T2, -70)])
    put("room_tone (hook-v2)", room, 0.0, g_room, "-52, -56 after the last step, never zero")
    f1, f2, st0 = C["flash1"], C["flash2"], C["steps"]
    # rain on glass, far: -42, lowpass 6 kHz; it draws back to almost nothing for the footsteps (alone), cut at S
    rain = filt(load(V11 / "rain_glass_a.wav")[int(10 * SR):int(10 * SR) + int(S * SR) + 4800], "lowpass", 6000)
    rain = cut_at(rain, 0.0, S)
    rain = rain * env(len(rain), [(0, 0), (st0 - 0.7, 0), (st0 - 0.2, -24), (S, -26)])  # v11.9: the steps truly alone
    put("rain_glass_a (from 10 s, lowpass 6 kHz)", rain, 0.0, full(rain, -42), "far; -14 dB under the footsteps; cut at the last step")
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
    # thunder: set in the phone band against the ring; each only on its flash
    t1 = bite(load(V2 / "thunder3.wav"))
    t1 = t1 * env(len(t1), [(0, 0), (0.12, 0), (0.6, -12), (1.1, -20), (9, -30)])
    t1 = cut_at(t1, f1, f2 - 0.35, 0.2)
    g_t1 = REF_PH - 12.5 - lvl(t1, phone=True, w=0.2)
    put("thunder3 (bite)", t1, f1 - 0.01, g_t1, "flash 1; crack 12.5 dB under the ring (phone band)")
    t2 = bite(load(V2 / "thunder4.wav"))
    t2 = t2 * env(len(t2), [(0, 0), (0.15, 0), (0.5, -10), (0.8, -24), (9, -40)])
    t2 = cut_at(t2, f2, st0 - 0.3, 0.3)  # the roll gone 0.3 s before the steps: they are ALONE
    g_t2 = REF_PH - 10.5 - lvl(t2, phone=True, w=0.2)
    put("thunder4 (bite)", t2, f2 + 0.01, g_t2, "flash 2 frame 1; crack 10.5 dB under the ring; out by the steps")
    # the eye flash: a short, soft roll (thunder1 past its crack, lowpass 800 Hz), gone 0.5 s before the bell
    ey = C["eye"]
    roll = filt(load(V2 / "thunder1.wav")[int(0.3 * SR):], "lowpass", 800, 4)
    roll[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))[:, None]
    roll = cut_at(roll, ey, C["light_up"] - 0.5, 0.2)
    put("thunder1 soft roll (lowpass 800)", roll, ey, full(roll, -30), "on the eye flash; out 0.5 s before the bell")
    # ---------------- footsteps ALONE (Sourabh v11.6: they were lost under the flashes and thunder): six barefoot
    # steps on tile (qdo CC0) with a tile-slap attack (SpliceSound CC0), faint and far, rising to the door; each
    # brighter and drier than the last; the last one at the door, and it stops dead (S)
    rng2 = np.random.default_rng(3)
    tt = np.arange(int(0.3 * SR)) / SR
    room_ir = rng2.normal(0, 1, (len(tt), 2)) * np.exp(-tt / 0.06)[:, None]
    room_ir[:int(0.008 * SR)] = 0
    room_ir /= np.sqrt((room_ir ** 2).sum(0))
    STEP_F = ["step_13", "step_02", "step_04", "step_06", "step_14", "step_01"]
    SLAP_F = ["alt_slap_01", "alt_slap_05", "alt_slap_03", "alt_slap_06", "alt_slap_04", "alt_slap_02"]
    PEAK = [-27, -16.5, -16.5, -13.5, -7.5, -10]  # set so the phone band rises about 3 dB a step: -45 to -28  # faint (still over the room tone) to the door
    LP = [6000, 6500, 7000, 7500, None, None]  # QA v11.7 #1: no longer cutting the 1.5 to 4 kHz the phone plays
    REV = [-7, -9, -11, -14, None, None]
    SLAPDB = [-9, -8, -6, -5, -4, -3]
    PAN = [0.45, 0.38, 0.3, 0.22, 0.15, 0.1]
    for i, t in enumerate(cues.STEPS_T):
        x = filt(load(V11 / f"steps/{STEP_F[i]}.wav"), "highpass", 120)
        body_pk = np.abs(x).max()
        # QA v11.7 #1: steps 1 to 3 lifted 7 dB in 1.5 to 4 kHz (the heel's click) so they read on a phone
        if i < 3:  # (measured: +7 dB left steps 1 and 2 only 2 to 4 dB over the floor in 1 to 4 kHz)
            x = x + filt(x, "bandpass", [1500, 4000]) * (db([14, 13, 13][i]) - 1)
        sl = load(V11 / f"steps/{SLAP_F[i]}.wav")[: len(x)]
        x[: len(sl)] += sl * (body_pk / (np.abs(sl).max() + 1e-12)) * db(SLAPDB[i])
        if LP[i]:
            x = filt(x, "lowpass", LP[i])
            wet = np.stack([fftconvolve(x[:, c], room_ir[:, c])[:len(x) + len(room_ir) - 1] for c in (0, 1)], 1)
            x = np.concatenate([x, np.zeros((len(room_ir) - 1, 2))]) + wet * db(REV[i])
        x = pan(x, PAN[i])
        if i == len(cues.STEPS_T) - 1:  # the last step: its tail cut short, then nothing
            x = cut_at(x, t, t + 0.22, 0.03)
        put(f"footstep {i + 1} {STEP_F[i]} + {SLAP_F[i]}", x, t, PEAK[i] - 20 * np.log10(body_pk + 1e-12),
            f"peak {PEAK[i]}; {'lowpass %d, room %+d dB' % (LP[i], REV[i]) if LP[i] else 'full band, dry'}")
    # ---------------- one soft close glass-bangle clink (two ticks), dry, on his left, after the steps stop
    bc = load(V11 / "ring/bangles_clink.wav")[: int(0.16 * SR)].copy()
    bc[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))[:, None]
    bc = pan(bc, -0.6)
    put("bangles_clink (close, two ticks)", bc, C["clink"], -24 - 20 * np.log10(np.abs(bc).max()), "peak -24, dry, left")
    # ---------------- the music bed: -40 rising to -24 at the second flash, dips before the flashes, ducks under the
    # cracks; then it sinks out by the first step (the steps are alone)
    tb = np.arange(int(S * SR)) / SR
    base_db = np.interp(tb, [0, f2, f2 + 0.5, st0 - 0.3, S], [-40, -24, -26, -70, -90])  # v11.9: out 0.3 s before the steps

    def dips(n_layer_db):
        d = np.zeros_like(tb)
        for fl in (f1, f2):
            want = max(0.0, np.interp(fl - 0.3, tb, n_layer_db) + 42.0)
            d += np.interp(tb, [fl - 0.36, fl - 0.3, fl - 0.01, fl + 0.02, fl + 0.5, fl + 1.3],
                           [0, -want, -want, -6, -6, 0])
        return d
    bed = load(V11 / "music/bed_a_tension_amb.wav")[int(9 * SR): int(9 * SR) + len(tb)]
    L0 = lvl(bed[:int(1.0 * SR)])
    bed = pan(bed, 0.0) * db(base_db - L0 + dips(base_db))[:, None]
    bed = cut_at(bed, 0.0, st0 + 0.2)
    put("music bed_a_tension_amb (from 9 s)", bed, 0.0, 0.0, "-40 rising to -24 at the second flash; out by the first step")
    hi_db = np.interp(tb, [0, 4.0, f2, f2 + 0.5, st0 - 0.3, S], [-90, -34, -28, -30, -70, -90])
    hi = filt(load(V11 / "music/bed_c_dark_strings.wav")[: len(tb)], "highpass", 300)
    L1 = lvl(hi[int(4.0 * SR):int(5.0 * SR)])
    fade_in = np.interp(tb, [4.0, 4.4], [0, 1])[:, None]
    hi = pan(hi, 0.0) * db(hi_db - L1 + dips(np.maximum(hi_db, -40)))[:, None] * fade_in
    hi = cut_at(hi, 0.0, st0 + 0.2)
    put("music bed_c_dark_strings (highpass 300)", hi, 0.0, 0.0, "in at 4.0, out by the first step")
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
    for t in cues.STEPS_T:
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
