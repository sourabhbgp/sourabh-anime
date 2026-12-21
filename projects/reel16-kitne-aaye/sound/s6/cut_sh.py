import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6"); os.makedirs("cuts-sh", exist_ok=True)
C = {"sh-7": (1.66, 2.56), "sh-4": (.08, 1.26), "sh-6": (.12, .98), "sh-9": (1.27, 1.98), "sh-8": (1.05, 1.66)}
for n, (a, b) in C.items():
    x = np.pad(fade(filt(load(f"takes/{n}.mp3", a, b), 85, "high"), .008, .04), int(.1 * SR)); sf.write(f"cuts-sh/{n}.wav", x / abs(x).max() * .7, SR, subtype="PCM_24")
