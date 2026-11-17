"""end3: the C chord in the three auditions, from music-only-end{A,B,C}.wav (export minus master, check_s1s2.py).
C lands = first 0.2 s window from 36.8 whose top pitch class is C (song tonic downbeat 145.967 = reel 37.0).
Levels: 100 ms RMS of the song layer (mono), dB re the C landing (37.0 to 37.3 mean). Out: end-measure.json."""
import json
import numpy as np
import soundfile as sf

SR = 48000
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
CUTS = {"A": 37.0, "B": 37.6, "C": 38.2}


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def top(m, t, w=0.2):
    a = int(t * SR); x = m[a:a + int(w * SR)] * np.hanning(int(w * SR))
    X = np.abs(np.fft.rfft(x, 1 << 15)); f = np.fft.rfftfreq(1 << 15, 1 / SR); ok = (f > 90) & (f < 2000)
    c = np.bincount(np.mod(np.round(12 * np.log2(f[ok] / 261.63)), 12).astype(int), X[ok] ** 2, 12)
    return NOTES[int(np.argmax(c))], float(c.max() / c.sum())


out = {}
for k, cut in CUTS.items():
    m = sf.read(f"music-only-end{k}.wav")[0].mean(1)
    lv = lambda t: rms_db(m[int((t - 0.05) * SR):int((t + 0.05) * SR)])
    land = next(t for t in np.round(np.arange(36.8, 37.6, 0.05), 2) if top(m, t)[0] == "C")
    ref = rms_db(m[int(37.0 * SR):int(37.3 * SR)])
    peak = max((lv(t), t) for t in np.arange(33.0, 37.0, 0.05))
    # C still sounding: windows from the landing whose top pitch class is C (or E/G of the triad), up to the cut
    ring = [(round(float(t), 2), top(m, t)[0]) for t in np.arange(37.0, cut + 1.0, 0.2)]
    gone = next((round(float(t), 2) for t in np.arange(cut, 41, 0.05) if lv(t) < ref - 30), None)
    out[k] = {"cut": cut, "c_lands": land, "c_rings_before_cut_s": round(cut - land, 2),
              "peak_before": {"t": round(float(peak[1]), 2), "db_re_landing": round(peak[0] - ref, 1)},
              "landing_db_abs": round(ref, 1), "at_cut_db_re_landing": round(lv(cut) - ref, 1),
              "at_cut_db_re_peak": round(lv(cut) - peak[0], 1),
              "after_cut_re_landing": [round(lv(cut + d) - ref, 1) for d in (0.25, 0.5, 0.75, 1.0)],
              "song_down_30dB_at": gone, "top_pitch_every_0.2s": ring}
    print(k, {x: out[k][x] for x in out[k] if x != "top_pitch_every_0.2s"})
    print("  ", ring)
json.dump(out, open("end-measure.json", "w"), indent=1)
