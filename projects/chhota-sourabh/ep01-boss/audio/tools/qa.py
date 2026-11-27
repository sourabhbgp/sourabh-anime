"""QA of a built version: Whisper per line on the PHONE-SIM final mix, speech vs music vs beds, cue/word overlaps."""
import sys, json, subprocess, io, difflib, unicodedata, re
import numpy as np, soundfile as sf, mlx_whisper
from scipy.signal import butter, sosfilt
V = sys.argv[1]; NAME = {"A": "bholu", "B": "mini", "A2": "bholu"}[V]; SR = 48000
T = json.load(open(f"timing-{V}.json"))
hi = [re.sub(r"\[[^\]]*\]\s*", "", m.group(1)).strip() for l in open("../script-hi.txt") if (m := re.match(r"\[[A-Z]+, \w+, \w+\] (.+)", l.strip()))]
bare = lambda t: "".join(c for c in t.lower() if unicodedata.category(c)[0] not in "PSZ")
b = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}-{NAME}.wav", "-af", "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=300,lowpass=f=3400", "-ar", "16000", "-f", "wav", "-"], capture_output=True).stdout
x, sr = sf.read(io.BytesIO(b))
out = []
for k, bt in enumerate(T["beats"]):
    a, e = max(0, bt["start"] - 0.1), bt["end"] + 0.1
    sf.write("/tmp/_qa.wav" if False else "stems/_qa.wav", x[int(a * sr):int(e * sr)], sr)
    got = mlx_whisper.transcribe("stems/_qa.wav", language="hi", path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"].strip()
    r = difflib.SequenceMatcher(None, bare(hi[k]), bare(got)).ratio()
    out.append((bt["id"], r, got))
    print(f"{bt['id']:12} phone-sim match {r:.2f}")
json.dump([{"id": i, "match": round(r, 2), "heard": g} for i, r, g in out], open(f"stems/{V}/qa-heard.json", "w"), ensure_ascii=False, indent=1)
# levels per 0.4 s: voice / music / bed in 300 Hz..4 kHz
def band(p):
    y, _ = sf.read(p); y = y.mean(1)
    return sosfilt(butter(2, [300, 4000], "bp", fs=SR, output="sos"), y)
st = {k: band(f"stems/{V}/{k}.wav") for k in ["voice", "music", "day", "night", "sfx"]}
def rdb(y, a, e): s = y[int(a * SR):int(e * SR)]; return 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-12)
print("speech-vs-music under lines (dB):", [round(rdb(st["voice"], b["start"], b["end"]) - rdb(st["music"], b["start"], b["end"]), 1) for b in T["beats"] if b["start"] < T["night_cut"]])
print("speech-vs-bed under lines (dB):", [round(rdb(st["voice"], b["start"], b["end"]) - rdb(st["day"] + st["night"], b["start"], b["end"]), 1) for b in T["beats"]])
Sh = {s["id"]: s for s in T["shots"]}
last_day = "07" if "07" in Sh else "06"; tab_end = Sh["10"]["end"] if "10" in Sh else Sh["09"]["end"]
for a, e, n in [(Sh["04"]["start"], Sh[last_day]["end"], f"S04-{last_day} gap"), (Sh["09"]["start"], tab_end, "table gap"), (T["grip"] + 1, T["total"] - 2.6, "grip")]:
    bed = st["day"] + st["night"]
    print(f"{n}: music over bed {rdb(st['music'], a, e) - rdb(bed, a, e):+.1f} dB")
words = [(w["s"], w["e"]) for b in T["beats"] for w in b["words"]]
for c in T["sfx"]:
    hit = [w for w in words if w[0] - 0.05 <= c["t"] + 0.15 and c["t"] <= w[1]]
    print(f"cue {c['t']:6.2f} {c['sound'][:40]:40} {'ON A WORD' if hit else 'gap ok'}")
o = subprocess.run(["ffmpeg", "-nostats", "-i", f"{V}-{NAME}.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
S = [float(m) for m in re.findall(r"S:\s*(-?[\d.]+)", o)]
print("max short-term", max(S), "LUFS;", o.split("Summary:")[1].replace("\n", " ")[:260])
