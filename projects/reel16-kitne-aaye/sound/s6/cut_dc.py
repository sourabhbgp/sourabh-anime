"""Cuts of the door cries, dry, natural level kept -> cuts-dc2/*.wav. bash run.sh cut_dc.py"""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("cuts-dc2", exist_ok=True)
C = {"cry-3": [("dc-cry-3", .02, 2.95)], "cry-5": [("dc-cry-5", 2.25, 4.68)], "cry-10": [("dc-two-5", 4.15, 6.52)], "cry-9": [("dc-cry-9", 1.42, 2.62)], "cry-7": [("dc-cry-7", .82, 3.0)], "cry-6": [("dc-cry-6", .10, 1.5)],
 "two-5": [("dc-two-5", .80, 1.62), .8, ("dc-two-5", 4.15, 6.52)], "two-1": [("dc-two-1", .72, 1.60), .8, ("dc-two-1", 2.78, 3.80)], "two-2": [("dc-two-2", .36, 1.15), .8, ("dc-two-2", 2.42, 3.40)], "two-4": [("dc-two-4", 0, .92), .8, ("dc-two-4", 2.95, 4.18)],
 "none-2": [("dc-none-2", .02, 3.75)], "none-3": [("dc-none-3", 0, 2.95)], "none-1": [("dc-none-1", .1, 4.1)]}
for n, P in C.items():
    x = np.concatenate([np.zeros(int(p * SR)) if isinstance(p, float) else fade(filt(load(f"takes/{p[0]}.mp3", p[1], p[2]), 85, "high"), .008, .06) for p in P]); x = np.pad(x, int(.1 * SR)); sf.write(f"cuts-dc2/{n}.wav", x / abs(x).max() * .7, SR, subtype="PCM_24")
