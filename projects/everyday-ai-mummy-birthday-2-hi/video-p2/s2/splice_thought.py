# S2 v7c (creator, 2026-10-07): "[gulps] Almari mein dekhta hoon, shayad kuch mil jaaye." REMOVED; the line re-ordered
# to "Kya karoon... Baarah bajne wale hain... kuch samajh nahi aa raha." by splicing the APPROVED take 3
# (media/voice/s2/approved/thought.wav, untouched) at its natural pauses. Phrases (10 ms RMS > -45 dBFS, checked against
# mlx-whisper large-v3 word times): "Kya karoon..." 0.20-1.11 | "kuch samajh nahi aa raha." 1.39-2.39 | "Baarah bajne
# wale hain..." 2.90-3.94 | [gulps] 4.45-4.55 | "Almari mein dekhta hoon," 4.95-5.81 | "shayad kuch mil jaaye." 6.08-6.95.
# Cuts, all inside pauses (every edge under -50 dBFS, asserted), 20 ms equal-power crossfades:
#   A = 0.00-1.25 ("Kya karoon...")  +  B = 2.65-4.25 ("Baarah bajne wale hain...", ends before the gulp's breath)
#   +  C = 1.25-2.65 ("kuch samajh nahi aa raha.", its own tail; the take's last sentence never reaches the file)
# Pauses in the new line: karoon -> Baarah 0.39 s, hain -> kuch 0.45 s (the take's own breath room on both sides).
#   .venv-voice/bin/python video-p2/s2/splice_thought.py   -> media/voice/s2/approved/thought-v7c.wav (4.25 s)
import subprocess, wave, numpy as np
SR = 48000; SRC = "media/voice/s2/approved/thought.wav"; DST = "media/voice/s2/approved/thought-v7c.wav"
PIECES = [(0.00, 1.25), (2.65, 4.25), (1.25, 2.65)]
XF = int(0.020 * SR)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float64)
def lvl(t): s = x[int((t - 0.015) * SR):int((t + 0.015) * SR)]; return 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9)
for a, b in PIECES:
    for e in (a, b):
        if 0.02 < e < len(x) / SR - 0.02: assert lvl(e) < -50, f"cut {e} is not in a pause ({lvl(e):.1f} dB)"
out = x[int(PIECES[0][0] * SR):int(PIECES[0][1] * SR)].copy()
for a, b in PIECES[1:]:
    seg = x[int(a * SR):int(b * SR)]
    w = np.linspace(0, np.pi / 2, XF)
    out[-XF:] = out[-XF:] * np.cos(w) + seg[:XF] * np.sin(w)
    out = np.concatenate([out, seg[XF:]])
with wave.open(DST, "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("thought-v7c.wav", f"{len(out) / SR:.3f} s; cut edges (dB):", [f"{e}:{lvl(e):.0f}" for a, b in PIECES for e in (a, b) if 0.02 < e < len(x) / SR - 0.02])
