"""Scene 2 gates: loudness (and vs Scene 1), her line vs the room, clicks, dropouts, digital silence, edges, mono,
phone band. Run from audio/S2: python check_s2.py"""
import json, re, subprocess, numpy as np
SR = 48000
T = json.load(open("timing.json")); B = T["beats"]
def load(p, ch=2, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + ["-i", p] + (["-t", str(t)] if t else [])
    x = np.frombuffer(subprocess.run(cmd + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x
def ebu(p, af=""):
    o = subprocess.run(["ffmpeg", "-i", p, "-af", (af + "," if af else "") + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1])
    S = [float(x) for x in re.findall(r" S:\s*(-?[\d.]+)", o)]
    return I, tp, S
def band_rms(x, lo, hi):
    from scipy import signal
    sos = signal.butter(4, [lo, hi], "bandpass", fs=SR, output="sos")
    return signal.sosfilt(sos, x)
def dbr(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
on, off = T["lines"][0]["voice_on"], T["lines"][0]["end"]
for v in ["A", "B"]:
    f = f"S2-FINAL-{v}.wav"
    I, tp, S = ebu(f)
    # short-term loudness over her line (3 s window ending just after it)
    k = int((off + 0.3) * 10)
    print(f"== {v}: integrated {I:.1f} LUFS, true peak {tp:.1f} dBTP, max short-term {max(S):.1f}, her line short-term {S[min(k, len(S)-1)]:.1f}")
    I2, tp2, _ = ebu(f.replace(".wav", ".mp3")); print(f"   mp3: {I2:.1f} LUFS, {tp2:.1f} dBTP")
    mix = load(f); m = mix.mean(1)
    d2 = np.abs(np.diff(m, 2)); loc = np.sqrt(np.convolve(m ** 2, np.ones(480) / 480, "same"))[1:-1] + 1e-4
    clk = np.flatnonzero(d2 > 40 * loc); print("   clicks:", len(clk), np.unique(np.round(clk / SR, 2))[:10])
    print("   edge rms dB start %.1f end %.1f" % (dbr(m[:480]), dbr(m[-480:])))
    fr = 480; e = 20 * np.log10(np.sqrt(np.mean(m[:len(m) // fr * fr].reshape(-1, fr) ** 2, 1)) + 1e-12)
    drop = [i * fr / SR for i in range(5, len(e) - 5) if e[i] < e[i - 5] - 18 and e[i] < e[i + 5] - 18]
    print("   dropouts:", len(drop), [round(x, 2) for x in drop[:10]], " digital silence frames:", int(np.sum(e < -90)))
    # mono fold-down loss
    print("   mono fold: L+R/2 vs stereo loudness diff %.1f dB" % (dbr(m) - dbr(mix.reshape(-1))))
    # stems in the phone band (300 Hz to 4 kHz): her line vs room under it, music vs room
    st = {n: load(f"stems-{v}/{n}.wav").mean(1) for n in ["voice", "room", "fx", "music"]}
    a, b = int(on * SR), int(off * SR)
    print("   phone band over her line: voice %.1f, room %.1f, music %.1f dB" % tuple(dbr(band_rms(st[n][a:b], 300, 4000)) for n in ["voice", "room", "music"]))
    if v == "B":
        for lab, (x0, x1) in [("music in", (B["she_sits"], B["hand_lifts"])), ("swell", (B["head_to_shoulder"], B["head_to_shoulder"] + 1.5)), ("hold", (B["settled_hold"][0], B["settled_hold"][1]))]:
            a, b = int(x0 * SR), int(x1 * SR)
            print(f"   {lab}: music {dbr(band_rms(st['music'][a:b], 300, 4000)):.1f} vs room {dbr(band_rms(st['room'][a:b], 300, 4000)):.1f} dB (phone band)")
    # phone sim: 300 Hz to 4 kHz mono, her line vs the 2 s before it
    ph = band_rms(m, 300, 4000)
    print("   phone sim: her line %.1f dB, room before (3.9-4.4 s) %.1f dB" % (dbr(ph[int(on * SR):int(off * SR)]), dbr(ph[int(3.9 * SR):int(4.4 * SR)])))
# Scene 1 lines in the final, short-term at each line end, for "level with Scene 1"
S1T = json.load(open("../S1/timing.json"))
_, _, S1S = ebu("../S1/S1-FINAL-snehithane.wav")
print("S1 lines short-term:", [round(S1S[min(int((l['end'] + 0.3) * 10), len(S1S) - 1)], 1) for l in S1T["lines"]])
I1, tp1, _ = ebu("../S1/S1-FINAL-snehithane.wav"); print(f"S1 final: {I1:.1f} LUFS {tp1:.1f} dBTP")
# her line alone (voice stem, mastered gain) vs Scene 1 voice stem: integrated speech loudness
_, _, _ = None, None, None
