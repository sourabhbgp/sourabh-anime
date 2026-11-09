#!/usr/bin/env python3
"""Find the track start T0 (track time at mix 16.0 s) so real high notes / fuller phrases land on the P5 swell windows.
Feature per 0.1 s: harmonic level (dB) and pitch height (spectral centroid of the harmonic part, in octaves).
Score: entry 16.0-16.4 quiet and low, 16.6-17.6 high + present; swells (28.3-29.9, 31.0-32.9, 33.3-35.0, 38.1-40.6) high and
fuller than the settle windows between; no near-silence inside a swell. Prints the best 5 T0 per track.
Run: .venv-parler/bin/python -I build/s1s2_p5_find_section.py <track> [<track> ...]"""
import sys, numpy as np, librosa
ENTRY = 16.0
SW = [(28.3, 29.9), (31.0, 32.9), (33.3, 35.0), (38.1, 40.6)]
SETTLE = [(20.6, 23.1), (25.5, 28.0), (35.6, 37.8)]
for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=22050, mono=True); H = librosa.effects.harmonic(y)
    hop = 2205
    rms = librosa.feature.rms(y=H, frame_length=4410, hop_length=hop)[0]; db = 20 * np.log10(rms + 1e-9)
    cen = librosa.feature.spectral_centroid(y=H, sr=sr, n_fft=4096, hop_length=hop)[0]; oc = np.log2(cen + 1)
    oc[db < db.max() - 40] = np.nan
    n = len(db); res = []
    def m(arr, a, b, T0):
        i, j = int((a - ENTRY + T0) * 10), int((b - ENTRY + T0) * 10)
        return arr[i:j] if 0 <= i and j <= n else None
    for T0 in np.arange(0, (n / 10) - 30, 0.1):
        e0, e1 = m(db, 16.0, 16.4, T0), m(db, 16.6, 17.6, T0)
        p1 = m(oc, 16.6, 17.6, T0); p0 = m(oc, 16.0, 16.4, T0)
        if e0 is None or m(db, 41.9, 42.1, T0) is None: continue
        sw_db = np.concatenate([m(db, a, b, T0) for a, b in SW]); st_db = np.concatenate([m(db, a, b, T0) for a, b in SETTLE])
        sw_oc = np.concatenate([m(oc, a, b, T0) for a, b in SW]); st_oc = np.concatenate([m(oc, a, b, T0) for a, b in SETTLE])
        if np.nanmin(sw_db) < db.max() - 35: continue          # a hole inside a swell
        lift = np.nanmean(e1) - np.nanmean(e0); up = np.nanmean(p1) - (np.nanmean(p0) if np.isfinite(np.nanmean(p0)) else np.nanmean(p1) - 0.5)
        sc = 0.15 * np.clip(lift, -5, 10) + 1.0 * np.clip(up, -1, 1.5) + 1.0 * (np.nanmean(sw_oc) - np.nanmean(st_oc)) + 0.08 * (np.nanmean(sw_db) - np.nanmean(st_db))
        end_mid = db[int((42.1 - ENTRY + T0) * 10)] > db.max() - 25    # still sounding at 42.1 (mid-phrase)
        res.append((sc + 0.3 * end_mid, T0, lift, up, np.nanmean(sw_oc) - np.nanmean(st_oc), np.nanmean(sw_db) - np.nanmean(st_db), end_mid))
    res.sort(reverse=True)
    print(f.split("/")[-1])
    for r in res[:6]: print(f"  T0 {r[1]:6.1f}  score {r[0]:.2f}  entry lift {r[2]:+.1f} dB, pitch up {r[3]:+.2f} oct | swells vs settle: pitch {r[4]:+.2f} oct, level {r[5]:+.1f} dB | sounding at 42.1: {r[6]}")
