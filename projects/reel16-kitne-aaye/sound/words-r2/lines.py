"""Old line now in the film and the new takes: file, rough window to search in. Used by meas.py, readback.py, build."""
O = {"w2": ("../../voice/s2v5/takes/papa-a1.mp3", 0, 2.24), "w3": ("../s3/takes/beta-agar-1.mp3", .15, 3.45), "w4a": ("../s4/takes/mum-result-4.mp3", .15, 1.55),
     "w4b": ("../s4/takes/beta-abhi-1.mp3", .02, 1.45), "w4c": ("../s4/takes/beta-tension-2.mp3", 0, 2.25), "w6": ("../s6/takes/papa-exam-5.mp3", 3.60, 6.40)}
W = {"w6-4": (3.40, 9), "w4b-3": (2.25, 4.0), "w6-1": (3.50, 6.56), "w6-3": (3.55, 6.48)}          # takes with another speaker before the line
import glob, os
TK = {k: sorted(os.path.basename(f)[:-4] for f in glob.glob(f"takes/{k}-*.mp3")) for k in O}
def spec(n): return (f"takes/{n}.mp3", *W.get(n, (0, 99)))
