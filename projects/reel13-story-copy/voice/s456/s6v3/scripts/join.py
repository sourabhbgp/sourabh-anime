"""Join a Scene 6 set at the reference starts (method of qa/s6v2/join.sh): each take's first active sound (within
30 dB of its peak) on 128.42 / 131.44 / 134.18 s, origin 126.5, 12.3 s long, raw levels, no tempo or pitch change.
Usage (from voice/s456): join.py out.mp3 l1.mp3 l2.mp3 l3.mp3"""
import sys, subprocess, numpy as np, librosa
out, files = sys.argv[1], sys.argv[2:5]; ref = [128.42, 131.44, 134.18]; ins, fl = [], []
for i, (f, r) in enumerate(zip(files, ref)):
    y, sr = librosa.load(f, sr=16000); db = 20 * np.log10(librosa.feature.rms(y=y, hop_length=160)[0] + 1e-9)
    st = np.where(db > db.max() - 30)[0][0] * 160 / sr; d = int(round((r - 126.5 - st) * 1000))
    ins += ["-i", f]; fl.append(f"[{i}:a]aresample=44100,adelay={max(d, 0)}:all=1[x{i}]"); print(f, "start", round(st, 2), "delay ms", d)
fc = ";".join(fl) + ";[x0][x1][x2]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=12.3[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[o]", "-ac", "1", "-c:a", "libmp3lame", "-q:a", "2", out], check=True)
