"""Proof that Scene 1 is the locked v3f: null each pre-limiter bus of mix <V> against hook-test/audio-v3/stems-v3f over
0 to 23.4 s (v3f's own end fade starts at 23.49). Music is checked separately (Mix A: none in Scene 1). Also nulls the final
mix against hook-audio-v3f.wav (after the bus limiter) over the same span. Usage: null_test.py A|B"""
import os, sys, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); OLD = os.path.join(os.path.dirname(HERE), "hook-test/audio-v3")
V = sys.argv[1]; SR = 48000; E = int(23.4 * SR)
def db(x): return 20 * np.log10(np.max(np.abs(x)) + 1e-12)
rows = []
for b in ["voices", "outside", "inside", "foley", "pre-limiter"]:
    a, _ = sf.read(os.path.join(OLD, "stems-v3f", f"{b}.wav")); n, _ = sf.read(os.path.join(HERE, f"stems-{V}", f"{b}.wav"))
    d = n[:E] - a[:E]
    if b == "pre-limiter":
        m, _ = sf.read(os.path.join(HERE, f"stems-{V}", "music.wav")); d = d - m[:E]   # Mix B adds music in Scene 1
    rows.append((b, db(a[:E]), db(d)))
a, _ = sf.read(os.path.join(OLD, "hook-audio-v3f.wav")); n, _ = sf.read(os.path.join(HERE, f"mix-{V}.wav"))
rows.append(("final mix (after limiter)", db(a[:E]), db(n[:E] - a[:E])))
m, _ = sf.read(os.path.join(HERE, f"stems-{V}", "music.wav")); rows.append(("music in Scene 1", db(m[:E]), db(m[:E])))
for b, p, d in rows: print(f"  {b:28s} peak {p:6.1f} dBFS | residual peak {d:7.1f} dBFS")
