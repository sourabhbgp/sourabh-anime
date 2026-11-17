"""Word timings (Whisper) of a take, words shown as index + time only (no Devanagari printed)."""
import sys, subprocess, numpy as np, mlx_whisper
SR = 16000
for p in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
    r = mlx_whisper.transcribe(x, language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo", word_timestamps=True)
    ws = [w for s in r["segments"] for w in s.get("words", [])]
    print(p, " | ".join(f"{i}:{w['start']:.2f}-{w['end']:.2f}" for i, w in enumerate(ws)))
    open(p.replace(".mp3", ".words.txt"), "w").write("\n".join(f"{w['start']:.2f}\t{w['end']:.2f}\t{w['word'].strip()}" for w in ws))
