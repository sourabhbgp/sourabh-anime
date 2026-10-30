"""Mix hook v11.2 (SOUND-v11.md v11.2 + Sourabh's dream change) on the cues_v112.py clock: build, drop, hit.
Near silence at frame 0, a music bed rising -40 -> -20 for 7.3 s (dips before each flash, ducks under each crack),
one creak, one gust, two thunders and a distant roll; at 7.3 a HARD cut of every layer to room tone; the old
telephone bell bursts in at 8.7 over the dark slit (inside the dream) and carries across the cut to the morning,
stopping by itself; morning beds only (no music). No phone buzz (we never see the phone at night).
Levels: dBFS, 100 ms RMS, full band (the critic's numbers); the thunders are set in the phone band against the
ring (the ring at least 8 dB over thunder 2). Master: one oversampled true-peak limiter, a plain gain toward
-14 LUFS that takes at most PUSH_MAX dB off the ring's peaks.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/mix_v112.py [--bangles]
Writes out/hook-test-v11.2-mix.wav (or v11.2b with --bangles: one faint glass-bangle clink at 8.1 s).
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
import cues_v112 as cues  # noqa: E402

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


def put(name, x, t, gain_db, note=""):
    i = int(round(t * SR))
    x = x[: max(0, N - i)] * db(gain_db)
    BUF[i:i + len(x)] += x
    LOG.append((t, name, float(gain_db), note))


def cut_at(x, t0, t_end, ramp=T2):
    """the clip (starting at t0) gone at t_end, over `ramp` (2 frames = the hard cut)"""
    n_end = int(round((t_end - t0) * SR))
    x = x[:max(0, n_end)].copy()
    r = min(len(x), int(ramp * SR))
    if r:
        x[-r:] *= np.linspace(1, 0, r)[:, None]
    return x


def main(bangles):
    S = C["silence"]
    # ---------------- the ring: the reference. The bell from its first strike on the light-up frame, dry at night
    ring = load(V11 / "ring/bell_a_room.wav")
    rings = [C["light_up"] + k for k in (0.0, 0.6, 1.8, 2.4, 3.6, 4.2)]  # 0.4 on, 0.2 off, 0.4 on, 0.8 off
    ring_db = [-1.0, -0.5, 0.0, 0.0, 0.0, 0.0]  # rising -9 -> -8 (steps only in the gaps)
    pts = []
    for st, g in zip(rings, ring_db):
        pts += [(st - 0.05, g), (st + 0.45, g)]
    r = ring[: int(round((C["ring_stop"] - C["light_up"]) * SR))] * env(int(round((C["ring_stop"] - C["light_up"]) * SR)), pts, C["light_up"])
    r[-int(0.005 * SR):] *= np.linspace(1, 0, int(0.005 * SR))[:, None]  # stops dead mid-burst, 5 ms
    REF_PH = lvl(r, phone=True, w=0.2)
    k = int(round((C["cut"] - C["light_up"]) * SR))
    post = r[k:]
    rng = np.random.default_rng(11)
    tt = np.arange(int(0.45 * SR)) / SR
    ir = rng.normal(0, 1, (len(tt), 2)) * np.exp(-tt / 0.07)[:, None]
    ir[:int(0.012 * SR)] = 0
    wet = np.stack([fftconvolve(post[:, c], ir[:, c])[: len(post) + len(ir) - 1] for c in (0, 1)], 1)
    wet *= np.sqrt((post ** 2).sum() / max((wet ** 2).sum(), 1e-12)) * db(-14)
    put("bell_a_room (dry, from its first strike)", r, C["light_up"], 0.0,
        f"the one hit; rings {', '.join(f'{x:.2f}' for x in rings if x < C['ring_stop'])}; stops {C['ring_stop']:.2f} mid-burst")
    put("bell room reverb (morning side)", wet, C["cut"], 0.0, "wet -14 dB")
    # the first strike sharpened (SOUND-v11: the bell rings up over 0.2 s): the first 50 ms of the Western Electric
    # bell (full in 2 ms) under ring 1 only, 6 dB down
    we = load(V11 / "ring/bell_c_we500.wav")[: int(0.05 * SR)].copy()
    we[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
    put("bell_c_we500 first strike (50 ms)", we, C["light_up"], lvl(r[:int(0.4 * SR)]) - 6 - lvl(we), "under ring 1 only")

    def full(x, target):
        return target - lvl(x)

    # ---------------- room tone: -52 under the night, -56 after the hard cut, out at the morning cut
    room = load(V2 / "room_tone.wav")
    room = np.concatenate([room, room])[: int((C["cut"] + T2) * SR)]
    g_room = full(room, -52)
    room = room * env(len(room), [(0, 0), (S, 0), (S + T2, -4), (C["cut"], -4), (C["cut"] + T2, -70)])
    put("room_tone (hook-v2)", room, 0.0, g_room, "-52, -56 after 7.3, never zero")
    # rain on glass, far: -42 steady, lowpass 6 kHz, cut dead at 7.3
    rain = filt(load(V11 / "rain_glass_a.wav")[int(10 * SR):], "lowpass", 6000)
    rain = cut_at(rain, 0.0, S)
    put("rain_glass_a (from 10 s, lowpass 6 kHz)", rain, 0.0, full(rain, -42), "far, steady; cut dead at 7.3")
    # the one gust: the strongest of wind_window_a (file 4.25 s) peaking at 2.75 on the curtain
    GUST, peak = 4.25, 2.75
    g0 = C["gust"]
    w = load(V11 / "wind_window_a.wav")[int((GUST - (peak - g0)) * SR): int((GUST + (3.45 - peak)) * SR)]
    w = pan(w, -0.2)
    g_w = -26 - lvl(w[int((peak - g0 - 0.3) * SR): int((peak - g0 + 0.3) * SR)])
    w = w * env(len(w), [(g0, -40), (C["w1"], -3), (peak, 0), (3.1, -8), (3.4, -60)], g0)
    put(f"wind gust (file {GUST - (peak - g0):.2f} s)", w, g0, g_w, f"the only wind: peak -26 at {peak}, gone by 3.4")
    # one creak, 0.7 s from inside the creak, stops dead (10 ms)
    cr = load(V11 / "door_creak_a.wav")[int(1.0 * SR): int(1.7 * SR)]
    cr = pan(cr, 0.1)
    cr[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
    put("door_creak_a (1.0 to 1.7 s)", cr, C["d1"], full(cr, -28), "on the D1 cut; stops dead")
    # thunder: set in the phone band against the ring (thunder 2 = ring - 9.5, thunder 1 = ring - 11.5)
    f1, f2, f3 = C["flash1"], C["flash2"], C["flash3"]
    t1 = bite(load(V2 / "thunder3.wav"))
    t1 = t1 * env(len(t1), [(0, 0), (0.12, 0), (0.6, -12), (1.2, -20), (9, -24)])
    t1 = cut_at(t1, f1, f2 - 0.35, 0.15)
    g_t1 = REF_PH - 11.5 - lvl(t1, phone=True, w=0.2)
    put("thunder3 (bite)", t1, f1 - 0.01, g_t1, "flash 1; crack 11.5 dB under the ring (phone band), roll -12 by 0.6 s")
    t2 = bite(load(V2 / "thunder4.wav"))
    t2 = t2 * env(len(t2), [(0, 0), (0.15, 0), (0.6, -12), (1.3, -18), (9, -22)])
    t2 = cut_at(t2, f2, f3 - 0.1, 0.3)
    g_t2 = REF_PH - 9.5 - lvl(t2, phone=True, w=0.2)
    put("thunder4 (bite)", t2, f2 + 0.01, g_t2, "flash 2 frame 1; crack 9.5 dB under the ring (phone band), roll -12 by 0.6 s")
    roll = filt(load(V2 / "thunder1.wav")[int(0.35 * SR):], "lowpass", 500, 4)
    roll[:int(0.15 * SR)] *= np.linspace(0, 1, int(0.15 * SR))[:, None]
    t3 = f3 + 0.4
    roll = cut_at(roll, t3, S)
    put("thunder1 distant roll (lowpass 500)", roll, t3, full(roll, -28), "0.4 s after the D3 flash, no crack; cut at 7.3")
    # ---------------- the music bed: -40 -> -20 (dB-linear) to 7.3, dips before the flashes, ducks under the cracks
    tb = np.arange(int(S * SR)) / SR
    base_db = -40 + 20 * tb / S

    def dips(n_layer_db):
        d = np.zeros_like(tb)
        for fl, depth in ((f1, None), (f2, None)):
            # to about -42 for the 0.3 s before the flash, then -6 under the crack for 0.5 s, back by +0.8
            want = np.interp(fl - 0.3, tb, n_layer_db) + 42.0
            d += np.interp(tb, [fl - 0.36, fl - 0.3, fl - 0.01, fl + 0.02, fl + 0.5, fl + 1.3],
                           [0, -want, -want, -6, -6, 0])
        d += np.interp(tb, [t3 - 0.05, t3 + 0.05, t3 + 0.8, t3 + 1.1], [0, -4, -4, 0])  # the distant roll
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
    # ---------------- the optional bangles (v11.2b)
    if bangles:
        bg = pan(load(V11 / "ring/bangles_clink.wav"), -0.35)
        put("bangles_clink", bg, C["bangles"], full(bg, -44), "v11.2b only: faint, slightly left, dry")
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
    ck = filt(load(V11 / "cooker_whistle.wav")[int(1.5 * SR): int(2.7 * SR)], "lowpass", 8000)
    ck = ck - filt(ck, "highpass", 3000, 1) * 0.3
    ck = pan(ck, -0.3)
    ck[:int(0.08 * SR)] *= np.linspace(0, 1, int(0.08 * SR))[:, None]
    ck[-int(0.35 * SR):] *= np.linspace(1, 0, int(0.35 * SR))[:, None]
    put("cooker_whistle (1.5 to 2.7 s, wall)", ck, C["cooker"], REF_PH - 20 - lvl(ck, phone=True, w=0.2), "through the wall")
    BUF[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]

    OUT.mkdir(exist_ok=True)
    v = cues.VERSION + ("b" if bangles else "")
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
    ap = argparse.ArgumentParser()
    ap.add_argument("--bangles", action="store_true")
    main(ap.parse_args().bangles)
