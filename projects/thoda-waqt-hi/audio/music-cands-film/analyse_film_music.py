"""Measure music candidates for Thoda Waqt (run with .venv-parler, which has librosa).

Per file: length, integrated LUFS, tempo, key estimate, percussive share, onsets/min, a 1 s loudness curve,
low/mid/high band share, and quiet / full sections. Writes JSON for the music page.
Usage: .venv-parler/bin/python analyse_film_music.py out.json file1 file2 ...
"""
import json, re, subprocess, sys
import numpy as np
import librosa

SR = 22050
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def lufs(path):
    err = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1]) if m else None


def key_of(y):
    c = librosa.feature.chroma_cqt(y=y, sr=SR).mean(1)
    best = (-9, "")
    for i in range(12):
        for prof, mode in ((MAJ, "major"), (MIN, "minor")):
            r = np.corrcoef(np.roll(prof, i), c)[0, 1]
            if r > best[0]:
                best = (r, f"{NAMES[i]} {mode}")
    return best[1], round(float(best[0]), 2)


def sections(db, thr_q, thr_f, min_len=4):
    """Runs of seconds below thr_q (quiet) or above thr_f (full)."""
    out = []
    for lab, test in (("quiet", lambda v: v <= thr_q), ("full", lambda v: v >= thr_f)):
        s = None
        for i, v in enumerate(list(db) + [None]):
            ok = v is not None and test(v)
            if ok and s is None:
                s = i
            if not ok and s is not None:
                if i - s >= min_len:
                    out.append([lab, s, i])
                s = None
    return sorted(out, key=lambda r: r[1])


def analyse(path):
    y, _ = librosa.load(path, sr=SR, mono=True)
    dur = len(y) / SR
    rms = librosa.feature.rms(y=y, frame_length=SR, hop_length=SR)[0]
    db = 20 * np.log10(rms + 1e-6)
    db = db - db.max()
    H, P = librosa.effects.hpss(y)
    perc = float(np.sum(P ** 2) / (np.sum(y ** 2) + 1e-9))
    onset_env = librosa.onset.onset_strength(y=y, sr=SR)
    ons = librosa.onset.onset_detect(onset_envelope=onset_env, sr=SR, units="time")
    tempo = float(np.atleast_1d(librosa.beat.beat_track(onset_envelope=onset_env, sr=SR)[0])[0])
    S = np.abs(librosa.stft(y, n_fft=2048)) ** 2
    f = librosa.fft_frequencies(sr=SR, n_fft=2048)
    tot = S.sum() + 1e-9
    bands = {"low<250": float(S[f < 250].sum() / tot), "mid250-2k": float(S[(f >= 250) & (f < 2000)].sum() / tot),
             "high>2k": float(S[f >= 2000].sum() / tot)}
    cent = librosa.feature.spectral_centroid(y=y, sr=SR, hop_length=SR)[0]
    # onsets per second, per 1 s bin
    on_s = np.bincount(np.floor(ons).astype(int), minlength=len(db))[:len(db)]
    med = float(np.median(db))
    key, kconf = key_of(y)
    return {
        "file": path.split("/")[-1], "dur": round(dur, 1), "lufs": lufs(path), "tempo": round(tempo),
        "key": key, "key_conf": kconf, "perc_share": round(perc, 3),
        "onsets_per_min": round(len(ons) / dur * 60), "bands": {k: round(v, 3) for k, v in bands.items()},
        "db_1s": [round(float(v), 1) for v in db], "onsets_1s": on_s.tolist(),
        "centroid_1s": [round(float(v)) for v in cent],
        "sections": sections(db, med - 6, -4),
    }


if __name__ == "__main__":
    res = [analyse(p) for p in sys.argv[2:]]
    json.dump(res, open(sys.argv[1], "w"), indent=0)
    for r in res:
        print(f"{r['file']}: {r['dur']}s {r['lufs']} LUFS {r['tempo']} BPM {r['key']} ({r['key_conf']}) "
              f"perc {r['perc_share']:.0%} ons/min {r['onsets_per_min']} bands {r['bands']}")
        print("   sections:", r["sections"])
