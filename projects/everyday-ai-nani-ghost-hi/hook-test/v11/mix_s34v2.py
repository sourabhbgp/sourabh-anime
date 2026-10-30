"""v2 (reviews/qa-s4-v1.md): re-timed to render_s34v2.py; three buzz pulses a phone speaker carries (saturated so its
harmonics sit in 400 Hz to 3 kHz) while the phone is lit; the earbud leak +4 dB and the colony -3 dB while the phone
rings; the cracker +6, the dog +8 (lowpass 3.5k); the wick catch onset (its phone-band onset) on the flame frame,
+8 dB, the crickets ducked around it; the C3 drop over the bag-to-empty dissolve.
v1: Mix S3 + S4 sound (hook-test/SOUND-s34.md) on the picture's clock (render_s34.py) and append it, unchanged, after
the APPROVED hook + S2 audio (out/hook-plus-s2-audio-v2.wav, 36.70 s): out/s4-v2-audio.wav, then mux out/s4-v2.mp4
with out/s4-v2-picture.mp4. SOUND-s34's levels are 100 ms RMS against speech at about -18; the approved S2 speech is
measured and the offset applied, so S3/S4 sit at the same distance under the reel's voices.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/mix_s34.py
"""
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
P = H.parents[1]
OUT, SFX = P / "out", P / "media/sfx/s34"
SR, FPS = 48000, 30
T = dict(s3=36.70, lit=37.60, unlit=39.40, c1=40.70, c2=41.70, bag=42.90, dis=43.50, c3=44.50, end=46.00)
T2 = 2 / FPS


def load(p):
    sr, x = wavfile.read(p)
    assert sr == SR, p
    x = x.astype(np.float64) / {np.dtype("int16"): 32768.0, np.dtype("int32"): 2.0 ** 31}.get(x.dtype, 1.0)
    return x.mean(1) if x.ndim > 1 else x


def db(g):
    return 10 ** (np.asarray(g) / 20.0)


def filt(x, kind, f, o=2):
    return sosfilt(butter(o, f, kind, fs=SR, output="sos"), x)


def rms100(x):
    w = int(0.1 * SR)
    return 20 * np.log10(max(np.sqrt((x[i:i + w] ** 2).mean()) for i in range(0, max(1, len(x) - w), w // 2)) + 1e-12)


def avg_rms(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)


def pan(x, p):
    a = (p + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], 1) * np.sqrt(2)


def fade(x, fi=0.0, fo=0.0):
    x = x.copy()
    if fi:
        n = int(fi * SR); x[:n] *= np.linspace(0, 1, n)
    if fo:
        n = int(fo * SR); x[-n:] *= np.linspace(1, 0, n)
    return x


def room(x, rt=0.25, seed=1, wet=-14):
    rng = np.random.default_rng(seed)
    t = np.arange(int(rt * SR)) / SR
    ir = rng.normal(0, 1, len(t)) * np.exp(-t / (rt / 6.9))
    ir[:int(0.01 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum())
    return x + fftconvolve(x, ir)[:len(x)] * db(wet)


def main():
    sr, A = wavfile.read(OUT / "hook-plus-s2-audio-v2.wav")
    dt = A.dtype
    A = A.astype(np.float64) / {np.dtype("int16"): 32768.0, np.dtype("int32"): 2.0 ** 31}.get(dt, 1.0)
    # the approved S2 speech (Beta's first line, 21.6 to 23.9) at 100 ms RMS: SOUND-s34's -18 maps onto it
    sp = A[int(21.6 * SR):int(23.9 * SR)].mean(1)
    speech = np.percentile([avg_rms(sp[i:i + 4800]) for i in range(0, len(sp) - 4800, 2400)], 80)
    OFF = speech - (-18.0)
    n = int(round((T["end"] - T["s3"]) * SR))
    buf = np.zeros((n, 2))

    def put(x, t, target, how="rms", note=""):
        x = x[: max(0, n - int(round((t - T["s3"]) * SR)))]
        cur = rms100(x.mean(1) if x.ndim > 1 else x) if how == "rms" else 20 * np.log10(np.abs(x).max() + 1e-12)
        g = db(target + OFF - cur)
        x = (x if x.ndim > 1 else pan(x, 0.0)) * g
        i = int(round((t - T["s3"]) * SR))
        buf[i:i + len(x)] += x
        print(f"{t:6.2f} {note} {target:+.0f} ({how})")

    s3_len = T["c1"] - T["s3"]
    L3 = int(s3_len * SR)
    # ---------- S3: his room, afternoon (in on the cut over 2 frames, out on the cut to S4 over 2 frames)
    col = room(filt(load(SFX / "s3_colony_afternoon.wav"), "lowpass", 7000), 0.25, 1, -14)[:L3]
    _t = np.arange(len(col)) / SR + T["s3"]
    col = col * db(np.interp(_t, [T["lit"] - 0.2, T["lit"], T["unlit"], T["unlit"] + 0.3], [0, -3, -3, 0]))
    put(pan(fade(col, T2, T2), 0.4), T["s3"], -38, note="colony through the window (right); -3 dB while the phone rings")
    kids = load(SFX / "s3_kids_far.wav")[:L3]
    put(pan(fade(kids, T2, T2), 0.55), T["s3"], -46, note="far kids")
    leak = load(SFX / "s3_earbud_leak.wav")[:L3]
    put(pan(fade(leak, T2, T2), 0.3), T["s3"], -48, note="earbud leak (with him), just audible")
    cr = load(SFX / "s3_cracker_far.wav")
    cr = cr[: int((T["c1"] - T["s3"] - 0.6) * SR)]
    put(pan(fade(cr, 0, 0.05), 0.6), T["s3"] + 0.5, -26, "peak", note="one far cracker")
    bz0 = load(P / "media/sfx/hook-v11/ring/vibrate_pulse.wav")[: int(0.55 * SR)]
    bz0 = bz0 / (np.abs(bz0).max() + 1e-9)
    rattle = filt(np.tanh(bz0 * 6.0), "bandpass", [400, 3000])  # the phone rattling on the blanket: harmonics a phone plays
    bz0 = fade(bz0 * 0.6 + rattle * 0.8, 0.005, 0.04)
    for k in range(3):  # three pulses, 0.55 on / 0.05 off (an incoming call), through the blanket
        put(pan(filt(bz0, "lowpass", 4500), -0.5), T["lit"] + 0.6 * k, -36, note=f"buzz pulse {k + 1} (S3b)")
    # ---------- S4: the courtyard at dusk (a new place on the cut; nothing shared)
    L4 = n - L3
    fc = load(SFX / "s4_crickets_far.wav")
    fc = np.concatenate([fc, fc[::-1]])[:L4]  # (5 s file, 5.3 s scene: continued reversed, crickets have no direction)
    d = int(0.012 * SR)
    st = np.stack([fc, np.concatenate([np.zeros(d), fc[:-d]])], 1)
    c3 = int((T["c3"] - T["c1"]) * SR)
    dis = int((T["dis"] - T["c1"]) * SR)
    wk_t = T["c2"] - T["c1"]
    _tt = np.arange(L4) / SR
    env = db(np.interp(_tt, [0, wk_t - 0.25, wk_t - 0.1, wk_t + 0.5, wk_t + 0.9, dis / SR, c3 / SR, 99],
                       [0, 0, -9, -9, 0, 0, -6, -6]))  # ducked around the wick; -6 over the dissolve
    dark = st.copy(); dark[:, 0] = filt(st[:, 0], "lowpass", 4000); dark[:, 1] = filt(st[:, 1], "lowpass", 4000)
    xf = np.clip((_tt - dis / SR) / ((c3 - dis) / SR), 0, 1)[:, None]
    st = (st * (1 - xf) + dark * xf) * env[:, None]
    st[:int(T2 * SR)] *= np.linspace(0, 1, int(T2 * SR))[:, None]
    put(st, T["c1"], -36, note="far crickets, wide; -6 dB and darker on C3")
    cc = load(SFX / "s4_cricket_close.wav")[:c3]
    cc = cc * db(np.interp(np.arange(len(cc)) / SR, [0, wk_t - 0.25, wk_t - 0.1, wk_t + 0.5, wk_t + 0.9, 99], [0, 0, -12, -12, 0, 0]))
    cc[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))
    put(pan(fade(cc, T2), -0.5), T["c1"], -42, note="one cricket close, left; stops dead on C3")
    br = load(SFX / "s4_neem_breeze.wav")
    br = np.concatenate([br, br])[:c3]
    br = fade(br, T2, (c3 - dis) / SR)  # out over the dissolve
    put(pan(br, 0.2), T["c1"], -40, note="neem breeze; out over 0.3 s on C3")
    dog = filt(load(SFX / "s4_dog_far.wav"), "lowpass", 3500)
    dog = room(dog, 1.2, 4, -6)
    put(pan(dog, 0.35), T["c1"] + 0.35, -32, "peak", note="far dog, once")
    wk = filt(load(SFX / "s4_wick_catch_alt.wav"), "lowpass", 6000)
    ph = filt(wk, "bandpass", [250, 8000], 4)
    w = int(0.01 * SR)
    e = np.array([np.sqrt((ph[i:i + w] ** 2).mean()) for i in range(0, len(ph) - w, w)])
    on = int(np.argmax(e > 0.25 * e.max())) * w / SR  # the onset a phone hears
    put(pan(wk, 0.0), T["c2"] - 1 / FPS - on, -22, "peak", note=f"wick catch, its phone-band onset 1 frame before the flame (onset {on:.2f} s in the file)")
    buf[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))[:, None]
    # one true-peak-safe ceiling on the new part only (it is quiet: nothing should touch it)
    pkv = np.abs(buf).max()
    if pkv > 0.84:
        buf *= 0.84 / pkv
    out = np.concatenate([A, buf])
    wavfile.write(OUT / "s4-v2-audio.wav", SR, out.astype(np.float32))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "s4-v2-picture.mp4"), "-i", str(OUT / "s4-v2-audio.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", str(OUT / "s4-v2.mp4")], check=True)
    o = subprocess.run(["ffmpeg", "-nostats", "-i", str(OUT / "s4-v2.mp4"), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = o[o.rfind("Summary"):]
    print(f"speech ref {speech:.1f} dBFS (offset {OFF:+.1f}); s34 part peak {20 * np.log10(np.abs(buf).max()):.1f} dBFS, "
          f"avg {avg_rms(buf.mean(1)):.1f}")
    print("s4-v2.mp4:", " | ".join(re.findall(r"(I:\s+-?[\d.]+ LUFS|Peak:\s+-?[\d.]+ dBFS)", s)))


if __name__ == "__main__":
    main()
