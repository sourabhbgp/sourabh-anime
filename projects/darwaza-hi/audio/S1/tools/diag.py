"""Which layer crowds a line on a phone: per stem, 10th percentile of voice-over-stem on voiced 50 ms frames."""
import json, sys, subprocess, numpy as np
SR = 48000; T = json.load(open("timing.json")); R0 = T["file_starts_at"]
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2"
def load(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", PH, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
st = {n: load(f"stems/{n}.wav") for n in ["voice", "beds", "fx", "subjective", "music", "music-B"]}
for L in T["lines"]:
    if L["id"] not in sys.argv[1:]: continue
    a, b = int((L["start"] - R0) * SR), int((L["end"] - R0) * SR); fr = 2400; n = (b - a) // fr * fr
    E = {k: 10 * np.log10(np.mean(v[a:a + n].reshape(-1, fr) ** 2, 1) + 1e-12) for k, v in st.items()}
    act = E["voice"] > E["voice"].max() - 20
    print(L["id"], " ".join(f"{k}:{np.percentile(E['voice'][act] - E[k][act], 10):5.1f}" for k in E if k != "voice"))
    worst = np.argsort(E["voice"][act] - np.log10(sum(10 ** (E[k][act] / 10) for k in ["beds", "fx", "music"])) * 10)[:5]
    tf = np.flatnonzero(act)[worst] * fr / SR + L["start"]
    print("   worst frames at", np.round(np.sort(tf), 2))
