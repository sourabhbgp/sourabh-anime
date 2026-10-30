"""Mix hook v11's sound from SOUND-v11.md on the cues_v11.py clock. Sounds: media/sfx/hook-v11 (SOURCES.md, all CC0 /
PD / ours) + the owned PD thunders and room tone in media/sfx/hook-v2. No music, nothing synthesized except our ring.

Levels: SOUND-v11 gives each layer relative to the ring = 0 dB. Here every layer is set by its loudest 200 ms RMS in
the phone band (250 Hz to 8 kHz) against the ring's, so the numbers in the table are what measure_v11 reads back.
Master: fixed gains, one oversampled true-peak limiter (192 kHz alimiter), then a plain gain toward -14 LUFS capped at
PUSH_MAX dB of limiting on the ring (SOUND-v11: the quiet parts are never raised on their own to chase the number).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/mix_v11.py
Writes out/hook-test-<VERSION>-mix.wav (48 kHz stereo 24-bit) and prints the placed cues, gates and loudness.
"""
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

sys.path.insert(0, str(Path(__file__).parent))
import cues_v11 as cues  # noqa: E402

C, P = cues.C, cues.P
SR = 48000
V2, V11 = P / "media/sfx/hook-v2", P / "media/sfx/hook-v11"
OUT = P / "out"
N = int(round(C["end"] * SR))
PUSH_MAX = 3.0   # dB the limiter may take off the ring's peaks to bring the hook toward -14 LUFS
CEIL = 0.84      # limiter ceiling (about -1.5 dBFS sample peak, so true peak stays <= -1 dBTP)
PHONE = butter(4, [250, 8000], "bandpass", fs=SR, output="sos")


def load(path, stereo=True):
    sr, x = wavfile.read(path)
    assert sr == SR, (path, sr)
    x = x.astype(np.float64) / {np.dtype("int16"): 32768.0, np.dtype("int32"): 2.0 ** 31}.get(x.dtype, 1.0)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    return x if stereo else x.mean(1)


def db(g):
    return 10 ** (g / 20.0)


def lvl(x):
    """loudest 200 ms RMS (25 ms hop) in the phone band, dBFS, of a mono or stereo signal"""
    m = x.mean(1) if x.ndim > 1 else x
    ph = sosfilt(PHONE, m)
    w, hop = int(0.2 * SR), int(0.025 * SR)
    v = [np.sqrt((ph[i:i + w] ** 2).mean()) for i in range(0, max(1, len(ph) - w), hop)]
    return 20 * np.log10(max(v) + 1e-12)


def ramp(n, pts):
    """dB envelope through (t, dB) points, t local to the clip (dB-linear)"""
    t = np.arange(n) / SR
    return db(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))[:, None]


def pan(x, p):
    """p -1 left .. +1 right (constant power) on a stereo signal"""
    a = (p + 1) * np.pi / 4
    m = x.mean(1)
    return np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2) * 0.5 + x * 0.5


def bite(x):
    """v9.7: more 2 to 5 kHz in the thunder's crack (its first 0.35 s) so phone speakers carry it"""
    hp = sosfilt(butter(2, [2000, 5000], "bandpass", fs=SR, output="sos"), x, axis=0)
    t = np.arange(len(x)) / SR
    return x + hp * 1.6 * np.clip(1 - t / 0.35, 0, 1)[:, None]


def fades(x, fin=0.0, fout=0.0):
    x = x.copy()
    if fin:
        n = min(len(x), int(fin * SR)); x[:n] *= np.linspace(0, 1, n)[:, None]
    if fout:
        n = min(len(x), int(fout * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
    return x


BUF = np.zeros((N, 2))
LOG = []


def put(name, x, t, gain_db, note=""):
    i = int(round(t * SR))
    x = x[: max(0, N - i)] * db(gain_db)
    BUF[i:i + len(x)] += x
    LOG.append((t, name, gain_db, note))


def main():
    T2 = 2 / cues.FPS  # the 2-frame bed swap at the cut
    cut = C["cut"]
    # ---------------- the ring: the reference (0 dB), dry, from sample 0 of a cycle on the light-up frame
    ring = load(V11 / "ring_marimba.wav")
    ring = ring + sosfilt(butter(2, 7000, "highpass", fs=SR, output="sos"), ring, axis=0) * (db(-3) - 1)  # -3 dB shelf-ish above 7 kHz: less hiss and spit on a phone
    REF = lvl(ring[: int(2.0 * SR)])
    n_ring = int(round((C["ring_stop"] - C["light_up"]) * SR))
    r = ring[:n_ring].copy()
    r[-int(0.005 * SR):] *= np.linspace(1, 0, int(0.005 * SR))[:, None]  # stops dead mid-cycle, 5 ms (no click)
    # after the cut: the bedroom's short room reverb (perspective), dry trimmed so the level before and after is equal
    k = int(round((cut - C["light_up"]) * SR))
    rng = np.random.default_rng(11)
    tt = np.arange(int(0.45 * SR)) / SR
    ir = rng.normal(0, 1, (len(tt), 2)) * np.exp(-tt / 0.07)[:, None]
    ir[:int(0.012 * SR)] = 0  # first reflections after 12 ms
    post = r[k:]
    wet = np.stack([fftconvolve(post[:, c], ir[:, c])[: len(post) + len(ir) - 1] for c in (0, 1)], 1)
    wet *= np.sqrt((post ** 2).sum() / max((wet ** 2).sum(), 1e-12)) * db(-14)
    trim = 1.0  # v11.1 (QA #9: about 2 dB down right after the cut): no dry trim, the reverb return 3 dB lower
    xf = int(0.003 * SR)
    g = np.ones(len(r)); g[k:] = trim; g[k - xf:k] = np.linspace(1, trim, xf)
    r = r * g[:, None]
    put("ring_marimba (dry, -3 dB > 7 kHz)", r, C["light_up"], 0.0, f"the only hit, cut mid-cycle at {C['ring_stop']:.2f}")
    put("ring room reverb (morning side)", wet, cut, 0.0, f"wet -14 dB, dry trimmed {20*np.log10(trim):+.1f} dB")

    def at(x, rel):
        """gain that puts layer x's loudest 200 ms phone-band RMS at rel dB under the ring"""
        return REF + rel - lvl(x)

    night_end = cut + T2
    # ---------------- night beds, at full from frame 0 (mid-storm), out over 2 frames at the cut
    room = load(V2 / "room_tone.wav")[: int(night_end * SR)]
    room = room * ramp(len(room), [(0, 0), (cut, 0), (night_end, -60)])
    put("room_tone (hook-v2)", room, 0.0, at(room, -45), "the floor, never off")
    rain = load(V11 / "rain_glass_a.wav")[int(10 * SR): int((10 + night_end) * SR)]
    g_rain = at(rain, -31)
    gc = C["curtain"] + 0.3
    f1, f2 = C["flash1"], C["flash2"]
    # a lull before each strike (the storm draws breath) so each crack lands out of a 15 dB dip (SOUND-v11 gate)
    rain = rain * ramp(len(rain), [(0, 0), (gc - 0.6, 0), (gc, 2), (gc + 0.3, 0), (f1 - 0.35, -11), (f1 + 0.3, -11),
                                   (f1 + 0.7, 0), (f2 - 0.6, 0), (f2 - 0.3, -6), (f2 + 0.3, -6), (C["creep"], -2),
                                   (C["close"], -13), (C["light_up"], -18), (cut, -18), (night_end, -70)])
    put("rain_glass_a (from 10 s)", rain, 0.0, g_rain, "-31 dB, +2 with the gust, glides to -44 by close")
    GUST = 4.25  # the strongest gust in wind_window_a.wav; its peak lands on the curtain's lift
    off = GUST - gc
    wind = load(V11 / "wind_window_a.wav")[int(off * SR): int((off + C["close"] + 0.2) * SR)]
    g_wind = REF - 24 - lvl(wind[int((gc - 0.4) * SR): int((gc + 0.4) * SR)])  # the gust's peak at -24
    wind = pan(wind, -0.15) * ramp(len(wind), [(0, 0), (gc + 0.1, 0), (f1 - 0.3, -15), (f1 + 0.3, -15), (f1 + 0.7, -2),
                                                (f2 - 0.6, -2), (f2 - 0.3, -10), (f2 + 0.3, -10), (C["n2c"], -8), (C["step"] - 0.2, -30), (C["step"], -70)])
    put(f"wind_window_a (from {off:.2f} s)", wind, 0.0, g_wind, f"gust peak -24 dB at {gc:.2f}; gone by the N4c cut")
    # v11.1 (QA #2): the curtain is drawn mid-billow, so a last gust plays under N4 (4.2 to 5.8) and the wind is gone
    # on the cut to N4c (curtain hanging still). A different gust of the same file (24.75 s), not the first one reused
    G2 = 24.75
    g2 = C["gust2"] + 0.35
    w2 = load(V11 / "wind_window_a.wav")[int((G2 - (g2 - C["n2c"])) * SR): int((G2 + (C["step"] - g2)) * SR)]
    g_w2 = REF - 26 - lvl(w2)
    w2 = pan(w2, -0.15) * ramp(len(w2), [(0, -30), (0.15, -8), (g2 - C["n2c"], 0), (g2 - C["n2c"] + 0.5, -4),
                                         (C["step"] - C["n2c"] - 0.15, -30), (C["step"] - C["n2c"], -70)])
    put(f"wind gust 2 (file {G2 - (g2 - C['n2c']):.2f} s)", w2, C["n2c"], g_w2, f"peak -26 dB at {g2:.2f}, under the billowing curtain; out on the N4c cut")
    creak = load(V11 / "door_creak_a.wav", stereo=False)[: int(1.85 * SR)]
    creak = pan(np.stack([creak, creak], 1), 0.15)
    creak = fades(creak, fin=0.0, fout=0.35)
    put("door_creak_a (0 to 1.85 s)", creak, 0.0, at(creak, -20), "from frame 0 with the swing, gone as the door stops")
    # ---------------- thunder, each on its own flash (the crack's first rise 20 ms after the lit frame)
    t1 = bite(load(V2 / "thunder3.wav"))
    dark1 = C["flash1"] + len(cues.FLASH1) / cues.FPS
    t1 = t1 * ramp(len(t1), [(0, 0), (dark1 - C["flash1"], 0), (dark1 - C["flash1"] + 0.4, -24), (99, -30)])
    t1 = fades(t1[: int((C["flash2"] - C["flash1"]) * SR)], fout=0.15)
    put("thunder3 (bite)", t1, C["flash1"] - 0.01, at(t1, -17), "flash1; roll -20 dB within 0.4 s of dark")
    t2 = bite(load(V2 / "thunder4.wav"))
    t2 = t2 * ramp(len(t2), [(0, 0), (C["n2c"] - C["flash2"], 0), (C["creep"] + 0.5 - C["flash2"], -30), (99, -60)])
    t2 = fades(t2[: int((C["creep"] + 0.8 - C["flash2"]) * SR)], fout=0.2)
    put("thunder4 (bite)", t2, C["flash2"] + 0.02, at(t2, -13), "flash2, the stronger; roll dies into the creep")
    # ---------------- v11.1: the music bed, S1 only (SOUND-v11 "Music bed"); levels relative to the creak's peak
    CREAK = REF - 20
    bed = load(V11 / "music/bed_a_tension_amb.wav")[int(9 * SR): int((9 + C["close"] + 0.7) * SR)]
    sw = C["close"] - 0.5
    pts = [(0, -60), (0.5, -18), (sw, -8), (C["close"], -8), (C["close"] + 0.08, -38), (C["close"] + 0.38, -40),
           (C["close"] + 0.6, -90)]
    env_db = np.interp(np.arange(len(bed)) / SR, [p[0] for p in pts], [p[1] for p in pts])
    for fl in (C["flash1"] - 0.01, C["flash2"] + 0.02):  # dip 6 dB in 30 ms before each crack, back over 0.8 s
        tt = np.arange(len(bed)) / SR
        env_db += np.interp(tt, [fl - 0.04, fl - 0.01, fl + 0.3, fl + 1.1], [0, -6, -6, 0])
    bed = pan(bed, 0.0) * db(env_db)[:, None]
    # calibrate on the swell's top (6.0 to 7.0): -8 under the creak there, including the source's own rise
    g_bed = CREAK - 8 - lvl(bed[int((sw - 0.5) * SR): int(C["close"] * SR)]) + 0.0
    put("music bed_a_tension_amb (from 9 s)", bed, 0.0, g_bed,
        f"its top {lvl(bed) + g_bed - REF:+.1f} dB re the ring; "
        "-18 under the creak at 0.5 s swelling to -8 by 6.5, dips 6 dB on each crack, -30 in 80 ms at close, gone by 7.6")
    # ---------------- morning (M1..M3), in over 2 frames on the cut, no pre-lap
    mlen = int((C["end"] - cut) * SR)
    col = load(V11 / "colony_morning.wav")[int(20 * SR): int(20 * SR) + mlen]
    col = fades(col, fin=T2)
    put("colony_morning (from 20 s)", col, cut, at(col, -24), "birds, crows, far colony: the one bed")
    bh = load(V11 / "bhajan_far_src.wav")[int(2 * SR): int(2 * SR) + mlen]
    bh = sosfilt(butter(2, [300, 3500], "bandpass", fs=SR, output="sos"), bh, axis=0)
    bh = np.tanh(bh * 4) / 4
    d = int(0.09 * SR)
    bh[d:] += bh[:-d] * db(-8)
    bh = fades(pan(bh, 0.5), fin=T2)
    put("bhajan_far (neighbour's speaker)", bh, cut, at(bh, -30), "bandpass 300-3.5k, saturation, 90 ms slap, toward the window")
    ck = load(V11 / "cooker_whistle.wav")[int(1.5 * SR): int((1.5 + C["end"] - C["cooker"] - 0.05) * SR)]
    ck = sosfilt(butter(2, 8000, "lowpass", fs=SR, output="sos"), ck, axis=0)
    ck = ck - sosfilt(butter(1, 3000, "highpass", fs=SR, output="sos"), ck, axis=0) * 0.3  # gentle top down: a wall
    ck = fades(pan(ck, -0.3), fin=0.08, fout=0.3)
    put("cooker_whistle (from 1.5 s, wall)", ck, C["cooker"], at(ck, -20), "kitchen, through the wall, after the ring stops")
    # end: 40 ms fade on the last frame
    BUF[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]

    OUT.mkdir(exist_ok=True)
    pre, final = OUT / f"hook-test-{cues.VERSION}-premix.wav", OUT / f"hook-test-{cues.VERSION}-mix.wav"

    def master(gain_db):
        wavfile.write(pre, SR, (BUF * db(gain_db)).astype(np.float32))
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af",
                        f"aresample=192000,alimiter=limit={CEIL}:level=disabled:attack=1:release=60,aresample=48000",
                        "-c:a", "pcm_s24le", str(final)], check=True)
        return loudness(final)

    peak = np.abs(BUF).max()
    base = 20 * np.log10(CEIL / peak)  # the ring's peak just at the ceiling
    I, lra, tp = master(base)
    gain = base + max(0.0, min(-14.0 - I, PUSH_MAX))
    I, lra, tp = master(gain)
    for t, n, g, note in sorted(LOG):
        print(f"{t:6.2f}  {n} ({g:+.1f} dB) {note}")
    print(f"ring ref {REF:.1f} dBFS phone band (file); master gain {gain:+.1f} dB "
          f"({gain - base:+.1f} dB into the limiter) -> {I:.1f} LUFS, LRA {lra:.1f}, true peak {tp:.1f} dBTP")
    print("wrote", final)


def loudness(path):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1))
    lra = float(re.search(r"LRA:\s+(-?[\d.]+) LU", s).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s[s.find("True peak"):]).group(1))
    return I, lra, tp


if __name__ == "__main__":
    main()
