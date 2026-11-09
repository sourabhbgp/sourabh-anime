"""Scan candidate baby recordings. Run with .venv-voice for Whisper (en words + times), with .venv-parler for pyin F0 per 2 s.
Usage: baby_scan.py f.wav ..."""
import sys, numpy as np
try:
    import mlx_whisper; MODE = "w"
except ImportError:
    import librosa; MODE = "f"
for p in sys.argv[1:]:
    print("==", p.split("/")[-1])
    if MODE == "w":
        tr = mlx_whisper.transcribe(p, language="en", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", condition_on_previous_text=False)
        ws = [(w["word"].strip(), w["start"]) for s in tr["segments"] for w in s.get("words", [])]
        print("  heard:", " ".join(f"{w}@{a:.1f}" for w, a in ws)[:1500])
    else:
        y, sr = librosa.load(p, sr=16000, mono=True)
        f0, v, _ = librosa.pyin(y, fmin=120, fmax=900, sr=sr, frame_length=1024, hop_length=320)
        t = np.arange(len(f0)) * 320 / sr; out = []
        for a in np.arange(0, t[-1], 2.0):
            m = (t >= a) & (t < a + 2) & v
            if m.sum() > 5: out.append(f"{a:.0f}:{np.median(f0[m]):.0f}")
        print("  F0/2s:", " ".join(out)[:900])
