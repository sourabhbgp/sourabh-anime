"""Reel 16 scene 5 "The bat", round 4 of the plan, 16.9 s, the piano runs through, the last 2.5 s are piano and room only. Plan: director/PLAN-S5-R4.md. Run from sound/s5, packages as ../s3/build_s3.py"""
import sys; sys.path.insert(0, "../s3")
from lib_r3 import *
os.chdir(f"{HERE}/../s5"); s = Scene3("s5", 16.9); T_ = "takes/"; X = f"{HERE}/src/"
s.line("over", T_ + "sis-over-4.mp3", [(0, 1.50, .07)], -2.5, .3, -10, 7000, ["SISTER Bhaiya,", "SISTER ek over?"])                    # 3 m off in the doorway
_l = load; two = {"8": T_ + "beta-snap-8.mp3", "6": T_ + "beta-snap-6.mp3"}; lib345.load = lambda f, a, b: (_l(two["8"], a, b) if a < 1 else _l(two["6"], a, b) * db(-3)) if f == "snap" else _l(f, a, b)      # "Dikhta nahi?" from take 8 (jumps out), "Padh raha hoon" from take 6 (sinks, 3 dB down; its P is clear on a phone)
s.line("snap", "snap", [(.03, .80, 1.47), (2.12, 3.35, 2.12)], .1, -.12, -20, None, ["BETA Dikhta nahi?", "BETA Padh raha hoon!"]); lib345.load = _l
s.line("breath-in", T_ + "beta-saans-1.mp3", [(1.42, 1.90, 3.21)], -9.5, -.1, -20, 8000, ["BETA (caught breath in)"])
s.line("breath-out", T_ + "beta-saans-2.mp3", [(2.22, 3.28, 5.21)], -9.5, -.1, -20, 7000, ["BETA (slow breath out)"])
s.line("bola", T_ + "sis-bola-2.mp3", [(0, 2.60, 9.84)], -1.5, .2, -20, None, ["SISTER Aapne bola tha,", "SISTER kisi ko nahi."])
s.line("kisi", T_ + "beta-kisi-9.mp3", [(.05, 1.75, 12.90)], -1.5, -.15, -20, None, ["BETA Tum 'kisi' thodi ho."])
s.hit("vessels", "src/fs-569388.mp3", 4.25, 7.95, .60, -29, 300, 2500, .45, -6, .05, .5)                                             # far washing-up, gone by 4.2
s.hit("sleeves", X + "fs-481075.mp3", 34.03, 34.28, 7.79, -20, 300, 4000, .1, -12, .03, .12)
s.hit("palms", X + "fs-481075.mp3", 34.03, 34.28, 14.45, -21, 250, 3500, .1, -18, .01, .1)
s.bed("room", flat(ROOM0 + .3 + 13.6 + 17.5, s.N), -33, [(0, 0), (30, 0)])
s.bed("crickets", crickets(1.0, s.N), -42, [(0, -12), (.06, 0), (30, 0)], .3)
lm = long_music(); z = round(Z5 * SR); s.mus = lm[z:z + s.N]
s.write(); sf.write("stems-r3/music-with-4s-more.wav", lm[z:].astype("float32"), SR, subtype="FLOAT")
