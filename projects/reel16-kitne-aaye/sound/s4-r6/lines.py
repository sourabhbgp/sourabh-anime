"""Nearest line now in the film (O) and the new takes (window in W when another speaker or more words are in the file)."""
O = {"m1": ("../s4/takes/beta-ask-5.mp3", 0, 1.05), "m2": ("../s4/takes/mum-result-4.mp3", .15, 1.55), "m3": ("../s4/takes/beta-abhi-1.mp3", .02, 1.45), "m4": ("../s4/takes/mum-result-4.mp3", .15, 1.55), "m5": ("../s4/takes/beta-tension-2.mp3", 0, 2.25)}
W = {"m3-2": (1.80, 3.80), "m4-2": (2.20, 3.70), "m5-2": (1.45, 3.90)}
import glob, os
TK = {k: sorted(os.path.basename(f)[:-4] for f in glob.glob(f"takes/{k}-*.mp3")) for k in O}
def spec(n): return (f"takes/{n}.mp3", *W.get(n, (0, 99)))
