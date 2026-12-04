"""Edge check per beat: LEAK = a sound burst in the last 0.4 s after >= 0.2 s of silence (the next voice leaking in),
LEADIN = the same at the start, CUT_END / CUT_START = the outer 50 ms still loud (> -40 dBFS before the fade: a word cut).
Nonverbal beats (giggle, crying) are bursts by nature: reported as INFO. Usage: <py> edges.py <wav>..."""
import sys
import numpy as np, parselmouth
for p in sys.argv[1:]:
    s = parselmouth.Sound(p); y = s.values[0]; sr = int(s.sampling_frequency); w = int(0.01 * sr)
    n = len(y) // w; db = 20 * np.log10(np.sqrt((y[:n*w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    loud = db > db.max() - 35
    flags = []
    def burst(seq):
        # seq: frames from the edge inward; a burst = loud frames at the edge region, then >= 20 quiet, then loud
        i = 0
        while i < len(seq) and not seq[i]: i += 1
        if i >= 40: return False
        j = i
        while j < len(seq) and seq[j]: j += 1
        k = j
        while k < len(seq) and not seq[k]: k += 1
        return (k - j) >= 20 and (j - i) < 30 and k < len(seq)
    if burst(loud[::-1][:120]): flags.append("LEAK?")
    if burst(loud[:120]): flags.append("LEADIN?")
    if db[-8:-5].max() > -40: flags.append(f"CUT_END({db[-8:-5].max():.0f})")
    if db[3:6].max() > -40: flags.append(f"CUT_START({db[3:6].max():.0f})")
    nv = any(x in p for x in ("giggle", "crying"))
    if flags:
        print(f"{'INFO ' if nv else ''}{p:46} {' '.join(flags)}")
