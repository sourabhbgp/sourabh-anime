"""Cut each take into its lines (at the first real pause after each line's last heard word) and measure every line:
length, pitch median and spread (semitones p10..p90), loudness, and the sound before the first word (a laugh).
Usage: .venv-voice/bin/python lines.py a b c    (reads takes/take-X.mp3 and takes/heard-X.txt; writes takes/cuts-X.json)"""
import sys, re, json, subprocess, numpy as np
D = "projects/darwaza-hi/audio/S1/takes/"
FIRST = ["ha", "mam", "yah", "jao", "bas", "mur", "ha"]          # first heard word of each line (l1..l6, guard)
LAST = ["beta", "pahanega", "pahanu", "karana", "ja", "dekhate"]  # last heard word of l1..l6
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
    # walk the heard words: line k ends at its LAST word (in order)
    ends, j = [], 0
    for k, lw in enumerate(LAST):
        while not H[j][2].startswith(lw): j += 1
        ends.append(H[j][1]); j += 1
    cuts = [0.0]
    for e in ends:
        q = [s for s in S if s[1] > e - 0.05 and s[0] < e + 0.8]
        a, b = q[0] if q else (e + 0.1, e + 0.1)
        cuts.append(round(max(a, e) + min(0.12, (b - max(a, e)) / 2), 3))
    cuts.append(len(x) / 16000)
    json.dump({"cuts": cuts, "silences": S}, open(D + f"cuts-{t}.json", "w"))
    print(f"take {t}: cuts {cuts}")
    for k in range(7):
        seg = x[int(cuts[k] * 16000):int(cuts[k + 1] * 16000)]
        f = f0(seg); st = 12 * np.log2(np.percentile(f, 90) / np.percentile(f, 10)) if len(f) > 5 else 0
        act = seg[np.abs(seg) > 0.02]
        print(f"   l{k + 1 if k < 6 else 'G'} {cuts[k + 1] - cuts[k]:5.2f}s  f0 med {np.median(f) if len(f) else 0:5.0f} Hz  spread {st:4.1f} st  max {np.percentile(f,95) if len(f) else 0:4.0f}  speech rms {20*np.log10(np.sqrt(np.mean(act**2))+1e-9):5.1f}")
