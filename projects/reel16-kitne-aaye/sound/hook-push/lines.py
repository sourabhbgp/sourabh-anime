"""Old lines nearest to the new takes, and the takes."""
import glob, os
O = {"sis": ("../s5/takes/sis-over-4.mp3", 0, 1.5), "beta": ("../s5/takes/beta-snap-8.mp3", 0, .85)}; W = {}
TK = {k: sorted(os.path.basename(f)[:-4] for f in glob.glob(f"takes/{k}-*.mp3")) for k in O}
def spec(n): return (f"takes/{n}.mp3", *W.get(n, (0, 99)))
