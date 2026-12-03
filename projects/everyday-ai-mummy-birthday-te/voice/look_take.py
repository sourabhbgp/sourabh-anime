#!/usr/bin/env python3
"""Print a take's pauses (silencedetect -35 dB, >= 0.12 s) and Whisper words with times. Usage: inspect.py [--lang te] take ..."""
import re, subprocess, sys, mlx_whisper
args = sys.argv[1:]; lang = "te"
if args[0] == "--lang": lang, args = args[1], args[2:]
for f in args:
    o = subprocess.run(["ffmpeg", "-i", f, "-af", "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]; e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
    d = float(re.findall(r"Duration: (\d+):(\d+):([\d.]+)", o)[0][2]) + 60 * float(re.findall(r"Duration: (\d+):(\d+):", o)[0][1])
    print(f"== {f}  dur {d:.2f}")
    print("  pauses:", " ".join(f"{a:.2f}-{b:.2f}" for a, b in zip(s, e + [d])))
    r = mlx_whisper.transcribe(f, language=lang, word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo-q4")
    print("  words:", " ".join(f"{w['word'].strip()}[{w['start']:.2f}-{w['end']:.2f}]" for sg in r["segments"] for w in sg.get("words", [])))
