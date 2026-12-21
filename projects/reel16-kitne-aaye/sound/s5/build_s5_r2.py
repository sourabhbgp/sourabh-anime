"""Reel 16 scene 5 "The bat comes down", round 3 of the plan, 16.8 s, the piano runs through. Plan: director/PLAN-S5-R3.md. Run from sound/s5, packages as ../s3/build_s3.py"""
import sys; sys.path.insert(0, "../s3")
from lib_r2 import *
os.chdir(f"{HERE}/../s5"); s = Scene2("s5", 16.8); T_ = "takes/"; X = f"{HERE}/src/"
s.line("over", T_ + "sis-over-4.mp3", [(0, 1.50, .07)], -2.5, .3, -10, 7000, ["SISTER Bhaiya,", "SISTER ek over?"])                    # 3 m off in the doorway
_l = load; two = {"8": T_ + "beta-snap-8.mp3", "6": T_ + "beta-snap-6.mp3"}; lib345.load = lambda f, a, b: (_l(two["8"], a, b) if a < 1 else _l(two["6"], a, b) * db(-3)) if f == "snap" else _l(f, a, b)      # "Dikhta nahi?" from take 8 (jumps out), "Padh raha hoon" from take 6 (sinks, 3 dB down; its P is clear on a phone)
s.line("snap", "snap", [(.03, .80, 1.47), (2.12, 3.35, 2.12)], .1, -.12, -20, None, ["BETA Dikhta nahi?", "BETA Padh raha hoon!"]); lib345.load = _l
s.line("breath-in", T_ + "beta-saans-1.mp3", [(1.42, 1.90, 3.21)], -9.5, -.1, -20, 8000, ["BETA (caught breath in)"])
s.line("breath-out", T_ + "beta-saans-2.mp3", [(2.22, 3.28, 4.93)], -9.5, -.1, -20, 7000, ["BETA (slow breath out)"])
s.line("bola", T_ + "sis-bola-2.mp3", [(0, 2.60, 8.94)], -1.5, .25, -15, None, ["SISTER Aapne bola tha,", "SISTER kisi ko nahi."])
s.line("kisi", T_ + "beta-kisi-9.mp3", [(.05, 1.75, 11.83)], -1.5, -.18, -15, None, ["BETA Tum 'kisi' thodi ho."])
s.line("mann", T_ + "beta-mann-2.mp3", [(0, 2.05, 13.66)], -2, -.12, -17, None, ["BETA Ab khelne ka mann nahi karta."])
s.hit("vessels", "src/fs-569388.mp3", 4.25, 7.95, .60, -29, 300, 2500, .45, -6, .05, .5)                                             # far washing-up, gone by 4.2
s.hit("sleeves", X + "fs-481075.mp3", 34.03, 34.28, 6.83, -20, 300, 4000, .1, -12, .03, .12)
s.hit("chair", "src/fs-590171.mp3", 0, .50, 7.50, -19, 200, 4500, -.1, -16, .04, .16, .05)                                            # the seat gives, once; no legs on the floor
s.hit("bat-slide", "../s1/src/fs-368654.mp3", 28.92, 29.40, 8.28, -18, 250, 5000, -.15, -11, .08, .14, .1)
s.hit("tick", "src/fs-735435.mp3", .465, .60, 8.80, -19, 300, 5000, -.1, -12, .002, .08)
s.hit("toe", "src/fs-735435.mp3", .105, .30, 10.26, -20, 250, 5000, 0, -13, .003, .1)                                                 # in the gap between her two halves
s.hit("palms", X + "fs-481075.mp3", 34.03, 34.28, 13.30, -21, 250, 3500, .1, -18, .01, .1)
s.hit("grip", "src/fs-734598.mp3", 6.28, 6.73, 14.28, -25, 400, 5000, .1, -20, .06, .12, .1)
s.bed("room", flat(ROOM0 + .3 + 13.6 + 17.5, s.N), -33, [(0, 0), (30, 0)])
s.bed("crickets", crickets(1.0, s.N), -42, [(0, -12), (.06, 0), (30, 0)], .3)
lm = long_music(); z = round(Z5 * SR); s.mus = lm[z:z + s.N]
s.write(); sf.write("stems-r2/music-with-4s-more.wav", lm[z:].astype("float32"), SR, subtype="FLOAT")
