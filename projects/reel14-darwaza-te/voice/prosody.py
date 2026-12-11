#!/usr/bin/env python3
"""Ear-proxy numbers for a cut line: duration, speech rate, pitch (median, p10-p90 range in semitones, final
fall/rise), loudness (RMS dB of voiced frames), voiced ratio (whisper/breathy reads have few voiced frames), and the
longest inner pause. Pitch: a plain normalised autocorrelation tracker (numpy only), 40 ms frames, 10 ms hop.
Usage: prosody.py file.wav [a:b] ...   (optional a:b = seconds inside the file)"""
import subprocess, sys
import numpy as np


def load(p, a=None, b=None):
    af = ["-af", f"atrim={a}:{b}"] if a is not None else []
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, *af, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def track(x, sr=16000, fmin=70, fmax=500):
    n, h = int(0.04 * sr), int(0.01 * sr)
    lo, hi = int(sr / fmax), int(sr / fmin)
    f0, rms = [], []
    for i in range(0, len(x) - n, h):
        fr = x[i:i + n] - x[i:i + n].mean()
        e = np.sqrt(np.mean(fr ** 2)) + 1e-12
        rms.append(20 * np.log10(e))
        ac = np.correlate(fr, fr, "full")[n - 1:]
        if ac[0] <= 0: f0.append(0); continue
        ac = ac / ac[0]
        k = lo + int(np.argmax(ac[lo:hi]))
        f0.append(sr / k if ac[k] > 0.45 else 0)
    return np.array(f0), np.array(rms)


def stats(x):
    f0, rms = track(x)
    loud = rms > rms.max() - 35
    v = (f0 > 0) & loud
    fv = f0[v]
    st = 12 * np.log2(fv / np.median(fv)) if len(fv) else np.array([0])
    # pauses: runs of quiet frames inside speech
    q = ~loud; best = cur = 0
    first, last = np.argmax(loud), len(loud) - np.argmax(loud[::-1])
    for z in q[first:last]:
        cur = cur + 1 if z else 0; best = max(best, cur)
    tail = fv[-max(1, len(fv) // 5):] if len(fv) else np.array([1])
    head = fv[:max(1, len(fv) // 5)] if len(fv) else np.array([1])
    return {"dur": round(len(x) / 16000, 2), "f0_med": round(float(np.median(fv)), 0) if len(fv) else 0,
            "range_st": round(float(np.percentile(st, 90) - np.percentile(st, 10)), 1),
            "end_vs_start_st": round(float(12 * np.log2(np.median(tail) / np.median(head))), 1),
            "voiced_dB": round(float(np.mean(rms[v])), 1) if v.any() else -99,
            "voiced_ratio": round(float(v.sum() / max(1, loud.sum())), 2), "max_pause_s": round(best * 0.01, 2)}


if __name__ == "__main__":
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        p = args[i]; a = b = None
        if i + 1 < len(args) and ":" in args[i + 1] and not args[i + 1].endswith((".wav", ".mp3")):
            a, b = map(float, args[i + 1].split(":")); i += 1
        print(p, "" if a is None else f"[{a}:{b}]", stats(load(p, a, b)))
        i += 1
