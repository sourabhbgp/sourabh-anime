# Lip flap states for S9 v3, ONE ARRAY PER SPEAKER, so her mouth never flaps on his crack (her laugh bursts in at file
# 11.58, over his last 0.24 s) and his never on her laugh. The approved s9-audio.mp3 (fast/song-march-2.mp3, 17.01 s) is
# his one take fast/march-2.wav at 0.00 and her part lines/short-S1-n-m1-2.wav at 11.32 (README; confirmed by the RMS
# onsets, STORYBOARD v3). Each speaker's part is laid at its offset into a 17.02 s track and run through scripts/lipflap.py
# (30 fps, frame 0 = file 0.00).
# Run from the P2 project root:  .venv-voice/bin/python video-p2/s9/flap_states.py  -> states-him.json, states-her.json
import json, subprocess, sys, wave
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; REPO = ROOT.parents[1]
V = ROOT / "media/voice/s9"; SR = 44100; N = int(17.02 * SR)
PARTS = {"him": [("fast/march-2", 0.00)], "her": [("lines/short-S1-n-m1-2", 11.32)]}
for who, parts in PARTS.items():
    x = np.zeros(N)
    for f, at in parts:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{f}.wav"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
        a = np.frombuffer(r.stdout, "<f4").astype(np.float64); i = int(round(at * SR)); a = a[:N - i]; x[i:i + len(a)] += a
    tmp = HERE / f"_flap-{who}.wav"
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    out = subprocess.run([sys.executable, str(REPO / "scripts/lipflap.py"), str(tmp), "30"], capture_output=True, text=True, check=True).stdout
    (HERE / f"states-{who}.json").write_text(out); tmp.unlink()
    st = json.loads(out)["states"]; print(who, len(st), "frames,", sum(1 for s in st if s), "open")
