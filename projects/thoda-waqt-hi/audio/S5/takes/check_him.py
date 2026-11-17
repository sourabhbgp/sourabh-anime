"""Whisper + pitch on his three takes (whole line), romanized similarity only."""
import subprocess, difflib, sys, numpy as np, mlx_whisper
sys.path.insert(0, "../../S1/girl-cast")
from measure import f0_track
SR = 16000
EXP = "और सुना तेरा क्या चल रहा है"
for p, a, b in [("him-1.mp3", 0.0, 3.0), ("him-2.mp3", 0.0, 2.0), ("him-3.mp3", 0.0, 1.9)]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
    r = mlx_whisper.transcribe(x, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", word_timestamps=True)
    t = r["text"].strip()
    sim = difflib.SequenceMatcher(None, t.replace("।","").replace(",","").replace("?",""), EXP).ratio()
    f0 = f0_track(x)
    env = np.sqrt(np.convolve(x**2, np.ones(640)/640, "same"))[::160]
    vo = len(f0) / max(1, int(np.sum(env > 0.02)))
    sp = 12*np.log2(np.percentile(f0,90)/np.percentile(f0,10)) if len(f0) > 3 else 0
    words = [(round(w["start"],2), round(w["end"],2)) for s in r["segments"] for w in s.get("words", [])]
    tail = f0[-15:] if len(f0) > 15 else f0
    print(f"{p}: sim {sim:.2f} nwords {len(t.split())} f0 {np.median(f0):4.0f} Hz spread {sp:4.1f} st voiced {vo:.2f} end-f0 {np.median(tail):4.0f} words {words}")
