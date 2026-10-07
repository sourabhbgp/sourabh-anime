# S7 v3 voice source: the APPROVED pieces back to back, never re-cut or re-spaced (STORYBOARD-v3 "Voice"):
#   approved/s7-audio.mp3 0.00 to 21.63 (beats 01 to 05, as v2; sample-identical to the beat wavs, lag 0)
#   + approved/beats/06-hb-cut.wav (3.39 s, -4 dB already baked) + approved/beats/07-reply.wav (2.77 s, take F1)
# Writes video-p2/s7/voice-src.wav (48 kHz mono float) and prints the 20 ms RMS windows (speech over -40 dBFS, any sound
# over -45) in voice-file time and scene time (+ LEAD). Run from the P2 root with .venv-voice python.
import subprocess, sys, wave, numpy as np
SR = 48000; A = "media/voice/s7/approved/"; LEAD = float(sys.argv[1]) if len(sys.argv) > 1 else 9.59
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
n05 = sum(int(round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", A + f"beats/{b}.wav"], capture_output=True, text=True).stdout) * SR))
          for b in ["01-khaana", "02-abhi", "03-woh", "04-koi-baat", "05-peeche"])
parts = [rd(A + "s7-audio.mp3")[:n05], rd(A + "beats/06-hb-cut.wav"), rd(A + "beats/07-reply.wav")]
x = np.concatenate(parts)
with wave.open("video-p2/s7/voice-src.wav", "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
print(f"pieces at file 0.00, {n05 / SR:.3f}, {(n05 + len(parts[1])) / SR:.3f}; total {len(x) / SR:.3f} s")
h = int(0.02 * SR); r = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + h] ** 2)) + 1e-9) for i in range(0, len(x) - h, h)])
for thr in (-40, -45):
    on = r > thr; out = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            out.append((i * 0.02, j * 0.02)); i = j
        else: i += 1
    print(f"over {thr} dBFS (file / scene):"); print("  " + "  ".join(f"{a:.2f}-{b:.2f}/{a + LEAD:.2f}-{b + LEAD:.2f}" for a, b in out if b - a >= 0.04))
