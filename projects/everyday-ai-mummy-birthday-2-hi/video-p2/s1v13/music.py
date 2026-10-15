# S1 v13 music: Sad Trio (Kevin MacLeod, CC BY 4.0, part 1's file; credit already in the caption), ONE layer, already
# playing at 0.00 (no fade-in), from file 30.0 s (a passage with notes in it: 30 to 44 s holds -36 to -40 LUFS short-term;
# the stop lands at file 43.1, mid-phrase, not on a cadence). LOW: -29 LUFS on 0 to CRASH. -6 dB under the scold (7.10 to
# 9.90, 0.15 s ramps); -3 dB "very low" back in her room (from 11.25); HARD STOP on the clang frame (13.10, 10 ms declick,
# no fade). Nothing after: true silence, no music under the title. Writes video-p2/s1v13/music.wav at FINAL level (added
# after the voice + foley gain, before the limiter).
import subprocess, json, wave, numpy as np
W = "video-p2/s1v13"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates/sad-trio.mp3"; SR = 48000
T = json.load(open(f"{W}/times.json")); DUR, CRASH = T["DUR"], T["CRASH"]
OFF, TARGET = 42.9, -26.0   # draft6: crash at 5.20 (42.9 keeps the clang on the sustained note, file 48.1); +3 dB in the lead-up   # draft3 M5: from 35.0 the clang lands on a sustained note (file 48.1), not a fading phrase end
ENV = [(0, 0), (CRASH, 0)]   # draft4: no scold, no duck; full hook level to the clang   # draft3 M5: no -3 dB tail; full hook level to the clang
def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])
r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(OFF), "-t", f"{CRASH:.3f}", "-i", M, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
seg = np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[:int(round(CRASH * SR))]
g = 10 ** ((TARGET - lufs(seg)) / 20); seg *= g
tt = np.arange(len(seg)) / SR; seg *= (10 ** (np.interp(tt, [a for a, _ in ENV], [d for _, d in ENV]) / 20))[:, None]
k = int(0.010 * SR); seg[-k:] *= np.linspace(1, 0, k)[:, None]          # the 10 ms declick, ending exactly on the clang sample
out = np.zeros((int(round(DUR * SR)), 2)); out[:len(seg)] = seg
with wave.open(f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print(f"music.wav: Sad Trio @{OFF}, gain {20 * np.log10(g):+.1f} dB, {lufs(seg):.1f} LUFS on 0 to {CRASH}, stop {CRASH}")
