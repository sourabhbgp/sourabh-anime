"""Whisper + pitch per candidate line segment of the Scene 3 takes (no Devanagari printed)."""
import subprocess, difflib, sys, numpy as np, mlx_whisper
sys.path.insert(0, "../../S1/girl-cast")
from measure import f0_track
SR = 16000
M, H, A = "थोड़ा खा ले बेटा", "हाँ माँ रख दो", "तू आया कर बात करने का मन नहीं है तो मत कर"
SEGS = [("food-1.mp3", 0.2, 1.65, M), ("food-2.mp3", 0.0, 1.55, M), ("food-3.mp3", 0.0, 1.45, M),
        ("food-1.mp3", 1.8, 3.4, H), ("food-2.mp3", 1.62, 3.15, H), ("food-3.mp3", 1.55, 3.1, H), ("food-3.mp3", 1.55, 4.05, H),
        ("frienda-1.mp3", 0.0, 3.5, A), ("frienda-1.mp3", 0.0, 4.6, A), ("frienda-2.mp3", 0.0, 3.35, A), ("frienda-3.mp3", 0.0, 3.28, A)]
for p, a, b, exp in SEGS:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
    t = mlx_whisper.transcribe(x, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"].strip()
    sim = difflib.SequenceMatcher(None, t.replace("।","").replace(",","").replace("?",""), exp).ratio()
    f0 = f0_track(x)
    env = np.sqrt(np.convolve(x**2, np.ones(640)/640, "same"))[::160]
    vo = len(f0) / max(1, int(np.sum(env > 0.02)))
    sp = 12*np.log2(np.percentile(f0,90)/np.percentile(f0,10)) if len(f0) > 3 else 0
    print(f"{p:14} {a:4}-{b:4}: sim {sim:.2f} words {len(t.split())} f0 {np.median(f0) if len(f0) else 0:4.0f} Hz spread {sp:4.1f} st voiced {vo:.2f}")
