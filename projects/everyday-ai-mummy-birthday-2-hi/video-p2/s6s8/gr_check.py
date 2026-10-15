# Limiter gain-reduction check (REVIEW: the S1 clang was crushed): 50 ms RMS of the pre-limiter signal vs the final mix,
# per event window. Run from P2 after join_full_v2.sh:
#   .venv-voice/bin/python video-p2/s6s8/gr_check.py <G1+X dB> <X dB> <S6 start s> <S7 start s>
import sys, wave, numpy as np
def rd(f):
    w = wave.open(f); n = w.getnframes(); sw = w.getsampwidth(); ch = w.getnchannels()
    x = np.frombuffer(w.readframes(n), {2: "<i2", 4: "<i4"}[sw]).astype(float) / (2 ** (8 * sw - 1))
    return x.reshape(-1, ch).mean(1) if ch > 1 else x
T = "out/join-tmp-v2"; GV, X, S6, S7 = (float(a) for a in sys.argv[1:5]); SR = 48000
pre = rd(f"{T}/pre.wav") * 10 ** (GV / 20) + rd(f"{T}/music.wav") * 10 ** (X / 20); out = rd(f"{T}/mix.wav")
LAG = 96                                   # alimiter attack 2 ms at 48 kHz: the output is 96 samples late (measured)
out = np.concatenate([out[LAG:], np.zeros(LAG)]); n = min(len(pre), len(out)); pre, out = pre[:n], out[:n]; h = int(0.05 * SR)
def env(x): k = len(x) // h; return 20 * np.log10(np.sqrt((x[:k * h].reshape(k, h) ** 2).mean(1)) + 1e-9)
def pk(x): return 20 * np.log10(np.abs(x).max() + 1e-9)
ep, eo = env(pre), env(out)
EV = [("S6 clang", S6 + 5.50, 1.6), ("S6 steps", S6 + 8.70, 0.4), ("S6 latch", S6 + 9.05, 0.15), ("S7 door fling", S7, 0.5)]
for name, t, d in EV:
    a, b = int(t / 0.05), int((t + d) / 0.05) + 1; m = ep[a:b] > -40; gr = (ep[a:b] - eo[a:b])[m].max() if m.any() else 0.0   # only windows with signal
    s, e = int(t * SR), int((t + d) * SR)
    print(f"{name:<14} at {t:7.2f}: pre-limit peak {pk(pre[s:e]):+6.1f} dBFS, final peak {pk(out[s:e]):+6.1f}, max 50 ms RMS {eo[a:b].max():6.1f}, gain reduction {gr:4.1f} dB")
gr_all = ep - eo; ok = ep > -40
print(f"whole reel: max gain reduction {gr_all[ok].max():.1f} dB at {np.argmax(np.where(ok, gr_all, -99)) * 0.05:.2f} s; reel peak {pk(out):.1f} dBFS")
others = np.ones(len(eo), bool); s6 = int((S6 + 5.5) / 0.05); others[s6:s6 + 32] = False
print(f"loudest 50 ms RMS outside the clang: {eo[others].max():.1f} at {np.argmax(np.where(others, eo, -99)) * 0.05:.2f} s; clang {eo[~others].max():.1f}")
