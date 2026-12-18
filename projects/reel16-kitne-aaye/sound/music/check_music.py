"""Measures the three options against cues.json's table. Run from sound/music, same packages as build_music.py (plus ffmpeg)."""
import sys; sys.argv = sys.argv[:1] + sys.argv[1:]
import re; exec(open("build_music.py").read().split('if __name__')[0])
v, fx, bed = rest(); V = pl.Meter(SR).integrated_loudness(v); L = lambda x: loud(x, .8)
bp = lambda x: np.repeat(sosfiltfilt(butter(4, [300, 8000], "band", fs=SR, output="sos"), x.mean(1))[:, None], 2, 1)
d = limit(v + fx + bed + rd(R2 + "piano.wav")[:NE]) - rd("../s1/s1-r3.wav")[:NE] if S == 0 else np.zeros((10, 2)); e = np.abs(d).max(1); i = np.where(e > 1e-5)[0]
print("voice", round(V, 1), "| rest vs r3: differs", (round(T0 + i[0] / SR, 2), round(T0 + i[-1] / SR, 2)) if len(i) else "nowhere", "max at", round(T0 + e.argmax() / SR, 2))
ROWS = [("4.00-5.60 first note", 4.0, 5.6), ("5.60-11.33 joy", 5.6, 11.33), ("11.50-15.20 the fall", 12.2, 14.6), ("15.25-20.80 sister, bat", 15.9, 20.2), ("20.80-22.10 hands", 21.0, 22.1), ("22.10-28.00 almirah", 23.2, 27.9), ("28.00-29.60 smile goes", 28.5, 29.6), ("tail 29.6-33.0", 29.6, 32.9)]
pv, pb = bp(v), bp(bed + fx); Vp = pl.Meter(SR).integrated_loudness(pv); b = L(bed); pbl = L(bp(bed))
for k in "123":
    z = rd(f"stems/music-{k}-with-tail.wav"); l = L(z); pz = bp(z); lp = L(pz); m = lambda c, a, q: 10 * np.log10(np.mean(10 ** (c[int((mv(a) - T0) * 100):int((mv(q) - T0) * 100)] / 10)))
    print(f"\noption {k}: row | music under voice, dB | phone band under phone voice | phone music over the room bed")
    for n, a, q in ROWS: print(f"  {n:26s} {m(l, a, q) - V:6.1f}   {m(lp, a, q) - Vp:6.1f}   {(m(lp, a, q) - m(pbl, a, min(q, 29.6))) if a < 29.5 else float('nan'):6.1f}")
    s = np.array([l[i:i + 100].mean() for i in range(0, len(l) - 130, 50)]) - V; print("  1 s windows:", " ".join(f"{T0 + .5 * i:.1f}:{x:.0f}" for i, x in enumerate(s)))
    fast = loud(z, .25)[:round((END - T0 + 3) * 100)] - V; print("  quietest 0.25 s under voice %.1f at %.2f" % (fast.min(), T0 + fast.argmin() / 100), "| steepest change of 1 s loudness %.1f dB/s" % (np.abs(l[100:-160] - l[:-260]).max()))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"opt-{k}.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[1]
    o = sf.read(f"opt-{k}.wav", dtype="int32")[0]; h = sf.read("../s1/hook-plus-s1-r3.wav", dtype="int32")[0]; n = round(4 * SR)
    print("  I", re.search(r"I:\s+(\S+)", r)[1], "LUFS | true peak", re.search(r"Peak:\s+(\S+)", r)[1], "| length", len(o) / SR, "| hook identical", bool((o[:n] == h[:n]).all()))
