"""What Whisper hears in a take, word by word with times, in Latin letters (no Devanagari printed).
Usage: .venv-voice/bin/python heard.py <audio> [out.txt]   (chunks at pauses, like split_take.py)"""
import sys, re, subprocess, json
import mlx_whisper
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
p = sys.argv[1]
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
e = subprocess.run(["ffmpeg", "-i", p, "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
ps = [(float(a) + float(b)) / 2 for a, b in zip(re.findall(r"silence_start: ([\d.]+)", e), re.findall(r"silence_end: ([\d.]+)", e))]
cuts, last = [0.0], 0.0
for i, q in enumerate(ps):
    nxt = ps[i + 1] if i + 1 < len(ps) else dur
    if nxt - last > 5.0 and q > last: cuts.append(q); last = q
cuts.append(dur)
out = []
for a, b in zip(cuts, cuts[1:]):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", p, "/tmp/_hc.wav"], check=True)
    tr = mlx_whisper.transcribe("/tmp/_hc.wav", language="hi", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")
    for sg in tr["segments"]:
        for w in sg.get("words", []):
            lat = transliterate(w["word"].strip(), sanscript.DEVANAGARI, sanscript.HK).lower()
            out.append((a + w["start"], a + w["end"], lat))
lines = [f"{s:6.2f}-{e:6.2f} {w}" for s, e, w in out]
txt = "\n".join(lines)
if len(sys.argv) > 2: open(sys.argv[2], "w").write(txt + "\n")
print(" ".join(f"[{s:.1f}]{w}" for s, e, w in out))
