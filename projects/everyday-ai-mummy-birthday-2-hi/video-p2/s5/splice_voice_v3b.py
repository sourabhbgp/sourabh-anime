# S5 v3b (creator, 2026-10-07): ChatGPT's "...wahi is card ki jaan hogi." REMOVED. The approved take
# (media/voice/s5/v2/approved/s5-audio.mp3, 14.76 s, untouched) is kept from 0.000 to 12.240: "Perfect nahi chahiye..."
# decays to -47 dB at 12.16 and -96 dB at 12.20; its natural tail kept, an 80 ms fade-out 12.16 to 12.24 (inside the
# silence), so the breath before "wahi" (12.26 to 12.46, -58 dB) and the sentence never reach the file.
#   .venv-voice/bin/python video-p2/s5/splice_voice_v3b.py   -> media/voice/s5/v2/approved/s5-audio-v3b.wav (12.24 s)
import subprocess, wave, numpy as np
SR = 48000; SRC = "media/voice/s5/v2/approved/s5-audio.mp3"; DST = "media/voice/s5/v2/approved/s5-audio-v3b.wav"
CUT, FADE = 12.24, 0.08
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float64)
y = x[:int(CUT * SR)].copy(); f = int(FADE * SR); y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
with wave.open(DST, "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
print("s5-audio-v3b.wav", f"{len(y) / SR:.3f} s")
