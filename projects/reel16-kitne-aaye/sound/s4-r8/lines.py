import glob, os
O = {"t": ("../s4-r6/takes/m2-1.mp3", .13, 1.80), "h": ("../s4-r6/takes/m3-2.mp3", 1.86, 3.68)}; W = {"h-2": (0, 99)}
TK = {k: sorted(os.path.basename(f)[:-4] for f in glob.glob(f"takes/{k}-*.mp3")) for k in O}
def spec(n): return (f"takes/{n}.mp3", *W.get(n, (0, 99)))
