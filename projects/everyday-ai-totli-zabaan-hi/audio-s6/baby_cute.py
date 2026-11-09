"""Scene 6 toddler, 'cuter': babble-3 pitched up WITHOUT formant preservation (rubberband R3 --fine, no -F: a smaller child),
softer attacks (transient softener), a baby-only de-harsh EQ before the tape chain. No recut: the whole file is processed as one.
Usage: baby_cute.py st [st ..] -> /tmp/cute-<st>.wav (dry) and /tmp/cute-<st>-spk.wav (through the speaker band), prints measures.
The same cute() is used by build_s6.py."""
import os, subprocess, sys, tempfile, numpy as np, soundfile as sf
from scipy import signal
SR = 48000
def _peq(x, f0, gdb, q):
    a_ = 10 ** (gdb / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    b = [1 + al * a_, -2 * np.cos(w), 1 - al * a_]; a = [1 + al / a_, -2 * np.cos(w), 1 - al / a_]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x)
def _shelf_hi(x, f0, gdb):   # RBJ high shelf, S=1
    A = 10 ** (gdb / 40); w = 2 * np.pi * f0 / SR; c, s = np.cos(w), np.sin(w); al = s / 2 * np.sqrt(2); r = 2 * np.sqrt(A) * al
    b = [A * ((A + 1) + (A - 1) * c + r), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - r)]
    a = [(A + 1) - (A - 1) * c + r, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - r]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x)
def rubber(x, st):
    pad = np.zeros(4800)
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", np.concatenate([pad, x, pad]), SR, subtype="FLOAT")
        subprocess.run(["rubberband", "-q", "--fine", "-p", str(st), f"{d}/i.wav", f"{d}/o.wav"], check=True, capture_output=True)
        y = sf.read(f"{d}/o.wav")[0]; return y[4800:4800 + len(x)]
def soften(x, depth_db=10.0, tau=0.022, k=1.0):
    """Softer attacks: a 5 ms level (longer than one pitch period, so no buzz) against a slow causal level (22 ms);
    while the level rises the gain is (slow/fast)^k, floor -depth_db, so each syllable onset ramps in over about
    15 to 30 ms instead of hitting. Steady parts and decays are untouched (gain 1)."""
    p = x ** 2; fast = np.sqrt(np.convolve(p, np.ones(240) / 240, "same") + 1e-14)
    al = 1 - np.exp(-1 / (tau * SR)); slow = np.sqrt(signal.lfilter([al], [1, al - 1], p) + 1e-14)
    g = np.clip((slow / fast) ** k, 10 ** (-depth_db / 20), 1.0); g = np.convolve(g, np.ones(240) / 240, "same")
    return x * g
def cute(x, st):
    y = rubber(x, st) if st else x.copy()
    y = soften(y)
    y = _peq(y, 3200, -5.0, 0.8)      # the harsh band (the tape speaker adds +2 dB at 2.8 kHz and saturates): baby only
    y = _shelf_hi(y, 5000, -3.0)      # a little less edge above it
    y = _peq(y, 420, 1.5, 1.0)        # keep a touch of body/voicing just above the tape's 320 Hz high pass, so the b stays voiced
    n = int(0.006 * SR); y[:n] *= np.sin(np.linspace(0, np.pi / 2, n)) ** 2
    return y
if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import librosa
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../media/sfx/s6/toddler-babble-3.wav"); x = sf.read(src)[0]
    def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x)
    def spk(x):
        y = butter(butter(x, 320, "high"), 300, "high"); y = butter(y, 5000, "low", 4); y = _peq(y, 850, 3, 1.4); y = _peq(y, 2800, 2, 1); return _peq(y, 180, -3, .8)
    for a in sys.argv[1:]:
        y = x.copy() if a == "raw" else cute(x, float(a))
        z = spk(y); f0, _, _ = librosa.pyin(librosa.resample(y, orig_sr=SR, target_sr=16000), fmin=150, fmax=900, sr=16000, frame_length=1024, hop_length=160); f = f0[~np.isnan(f0)]
        def band(s, lo, hi):
            F, P = signal.welch(s, SR, nperseg=4096); m = (F >= lo) & (F < hi); return 10 * np.log10(P[m].sum() + 1e-20)
        crest = 20 * np.log10(np.abs(z).max() / np.sqrt((z[np.abs(z) > 1e-4] ** 2).mean()))
        print(f"st={a:5s} f0 med {np.median(f):.0f} p10-90 {np.percentile(f,10):.0f}-{np.percentile(f,90):.0f}  tape crest {crest:.1f} dB  harsh 2.5-4.5k share on tape {band(z,2500,4500)-band(z,300,5000):.1f} dB")
        sf.write(f"/tmp/cute-{a}.wav", y, SR, subtype="FLOAT"); sf.write(f"/tmp/cute-{a}-spk.wav", z, SR, subtype="FLOAT")
