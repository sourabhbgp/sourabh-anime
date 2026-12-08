import sys, numpy as np, soundfile as sf
sys.path.insert(0, "sound/r13"); from f0_lines import f0_stats
from r13lib import phrases, rd
for f in sys.argv[1:]:
    x = rd(f); ph = phrases(x)
    print(f.split("beats/")[-1], "len %.2f" % (ph[-1][1] - ph[0][0]), [(p, q, f0_stats(x[int(p * 48000):int(q * 48000)], 48000)[1]) for p, q in ph])
