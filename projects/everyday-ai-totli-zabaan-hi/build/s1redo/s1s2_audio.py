"""Scene 1 (J2 0 to 36.5 untouched) + short Scene 2 (5.6 s) cut from J2 with equal-power crossfades.
J2 sources: reach 36.5-38.1 (lean, br1), close 38.6-41.1 (br3 give-up at J2 40.17 -> new 39.67), back 43.0-44.5 (lie, chest).
Out: audio-s1-test/mix-S1S2-P-short.wav"""
import soundfile as sf, numpy as np, os
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
x, sr = sf.read(f"{P}/audio-s1-test/mix-S1S2-J2-final.wav", always_2d=True)
def seg(a, b): return x[int(a*sr):int(b*sr)].copy()
XF = int(0.25*sr)
def join(A, B):
    t = np.linspace(0, np.pi/2, XF)[:, None]
    mid = A[-XF:]*np.cos(t) + B[:XF]*np.sin(t)
    return np.concatenate([A[:-XF], mid, B[XF:]])
out = seg(0, 38.1 + 0.125)                       # Scene 1 + the reach, crossfades centred on the cuts
out = join(out, seg(38.6 - 0.125, 41.1 + 0.125))
out = join(out, seg(43.0 - 0.125, 44.5 + 0.6))  # a little tail for the fade
n = int(42.1*sr); out = out[:n]
f = int(0.8*sr); out[-f:] *= np.linspace(1, 0, f)[:, None]
sf.write(f"{P}/audio-s1-test/mix-S1S2-P-short.wav", out, sr, subtype="PCM_24"); print(len(out)/sr)
