"""Reel 16 scene 5 "The bat comes down", 16.3 s, no music. Plan: director/PLAN-S5-R2.md. Run from sound/s5, packages as ../s3/build_s3.py"""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s5"); s = Scene("s5", 16.3); T_ = "takes/"; X = f"{HERE}/src/"
s.line("over", T_ + "sis-over-4.mp3", [(0, 1.50, .07)], -2.5, .3, -10, 7000, ["SISTER Bhaiya,", "SISTER ek over?"])                    # 3 m off in the doorway
s.line("snap", T_ + "beta-snap-4.mp3", [(.02, 1.85, 1.52)], 1.5, -.12, -20, None, ["BETA Dikhta nahi?", "BETA Padh raha hoon!"])    # 3 dB over his normal
s.line("bola", T_ + "sis-bola-2.mp3", [(0, 2.60, 8.25)], -1.5, .25, -15, None, ["SISTER Aapne bola tha,", "SISTER kisi ko nahi."])
s.line("kisi", T_ + "beta-kisi-1.mp3", [(.02, 1.60, 10.87)], -1.5, -.18, -15, None, ["BETA Tum 'kisi' thodi ho."])
s.line("mann", T_ + "beta-mann-2.mp3", [(0, 2.05, 12.92)], -2, -.12, -17, None, ["BETA Ab khelne ka mann nahi karta."])
s.hit("vessels", "src/fs-569388.mp3", 28.19, 28.80, .52, -29, 300, 2500, .45, -6, .02, .2)
s.hit("bat-slide", "../s1/src/fs-368654.mp3", 28.92, 29.40, 6.00, -18, 250, 5000, -.15, -11, .08, .14, .1)
s.hit("tick", "src/fs-735435.mp3", .465, .60, 6.65, -23, 300, 5000, -.1, -12, .002, .08)
s.hit("toe", "src/fs-735435.mp3", .105, .30, 8.05, -20, 250, 5000, 0, -13, .003, .1)
s.hit("palms", X + "fs-481075.mp3", 34.03, 34.28, 12.36, -22, 250, 3500, .1, -18, .01, .1)
s.hit("grip", "src/fs-734598.mp3", 6.28, 6.73, 13.72, -25, 400, 5000, .1, -20, .06, .12, .1)
b = load("../s2r3b/src/fs-828204.mp3", 2.1, 3.95); b = np.interp(np.arange(0, len(b) - 1, .88), np.arange(len(b)), b)                 # another part of the recording than scene 2, two semitones lower: a different bike, further off
s.fx["two-wheeler"] = pan(room(s.put(fade(band(b, 150, 2000), .6, .8), 6.75) , -8), -.35); s.fx["two-wheeler"] *= db(V0 - 31) / np.sqrt(np.mean(s.fx["two-wheeler"][round(7.1 * SR):round(8.1 * SR)] ** 2))
s.bed("room", flat(ROOM0 + .3 + 13.6 + 17.5, s.N), -33, [(0, 0), (30, 0)])
s.bed("crickets", crickets(1.0, s.N), -42, [(0, -12), (.06, 0), (30, 0)], .3)
s.write()
