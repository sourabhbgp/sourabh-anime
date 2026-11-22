"""Cut each S2 take into its lines (at the first real pause after each line's last heard word) and measure every line:
length, words per second, pitch median and spread (semitones p10..p90), loudness, and sound before the first word.
Usage: .venv-voice/bin/python lines.py a b c   (run from projects/darwaza-hi/audio/S2; writes takes/cuts-X.json)"""
import sys, re, json, subprocess, numpy as np
D = "takes/"
ANCH = [("ai", 1), ("gae", 0), ("bheja", 1), ("thika", 1), ("uthi", 1), ("karata", 1)]   # anchor word, +words to the line's last
NW = [5, 6, 8, 12, 8, 5]
def load(p, sr=16000):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(x, np.float32).astype(float)
def sil(p):
    e = subprocess.run(["ffmpeg", "-i", p, "-af", "silencedetect=n=-40dB:d=0.15", "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", e)), map(float, re.findall(r"silence_end: ([\d.]+)", e))))
def f0(x, sr=16000, lo=70, hi=500):
    fr, hop, out = 640, 160, []
    for i in range(0, len(x) - fr, hop):
        s = x[i:i + fr]
        if np.sqrt(np.mean(s ** 2)) < 0.02: continue
        d = np.array([np.sum((s[:fr // 2] - s[t:t + fr // 2]) ** 2) for t in range(sr // hi, sr // lo)])
        c = d / (np.cumsum(d) / np.arange(1, len(d) + 1) + 1e-12)
        k = np.argmin(c)
        if c[k] < 0.25: out.append(sr / (k + sr // hi))
    return np.array(out)
for t in sys.argv[1:]:
    p = D + f"take-{t}.mp3"; x = load(p); S = sil(p)
    H = [(float(a), float(b), w) for a, b, w in (re.match(r"\s*([\d.]+)-\s*([\d.]+) (.+)", l).groups() for l in open(D + f"heard-{t}.txt"))]
    ends, firsts, j = [], [], 0
    for w, k in ANCH:
        firsts.append(H[j][0])
        while not H[j][2].startswith(w): j += 1
        j += k; ends.append(H[j][1]); j += 1
    cuts = [0.0]
    for e in ends:
        q = [s for s in S if s[1] > e - 0.05 and s[0] < e + 0.8]
        a, b = q[0] if q else (e + 0.1, e + 0.1)
        cuts.append(round(max(a, e) + min(0.12, (b - max(a, e)) / 2), 3))
    cuts.append(len(x) / 16000)
    json.dump({"cuts": cuts, "silences": S, "first_word": firsts, "last_word": ends}, open(D + f"cuts-{t}.json", "w"))
    print(f"take {t}: cuts {cuts}")
    for k in range(6):
        seg = x[int(cuts[k] * 16000):int(cuts[k + 1] * 16000)]
        f = f0(seg); st = 12 * np.log2(np.percentile(f, 90) / np.percentile(f, 10)) if len(f) > 5 else 0
        act = seg[np.abs(seg) > 0.02]
        # speech span: first sound to last word
        on = next((s[1] for s in S if s[0] <= cuts[k] + 0.02 and s[1] > cuts[k]), cuts[k])
        span = ends[k] - firsts[k]
        print(f"   l{k + 1} {cuts[k + 1] - cuts[k]:5.2f}s  words {span:4.2f}s ({NW[k] / span:3.1f} w/s)  pre-word {firsts[k] - on:4.2f}s  "
              f"f0 med {np.median(f) if len(f) else 0:4.0f} Hz  spread {st:4.1f} st  p95 {np.percentile(f, 95) if len(f) else 0:4.0f}  rms {20 * np.log10(np.sqrt(np.mean(act ** 2)) + 1e-9):5.1f}")
