"""Versions of the knees on the tile, dry -> cuts-knees/*.wav. bash run.sh knees_try.py"""
import sys; sys.path.insert(0, "../s3")
from lib345 import *
os.chdir(f"{HERE}/../s6")
pk = lambda x, ms=10: x / np.sqrt(np.convolve(x ** 2, np.ones(int(ms * 48)) / int(ms * 48), "same").max()); P = lambda x, g=0: pk(x) * db(g)
def lay(*L):
    y = np.zeros(round(1.8 * SR))
    for x, at in L: p = abs(x).argmax(); i = round(at * SR) - p; q = x[max(0, -i):]; i = max(0, i); y[i:i + len(q)] += q
    return y
thud = lambda lo, hi: fade(band(load("src/fs-496187.mp3", .035, .33), lo, hi), .006, .12)          # a light body thud through clothing
sand = lambda lo, hi: fade(band(load("src/fs-841852.mp3", .22, .87), lo, hi), .02, .3)               # falling on the knees
elb = lambda a, lo, hi: fade(band(load("src/fs-369889.mp3", a, a + .5), lo, hi), .004, .25)         # an elbow on tile
clo = fade(band(load("../s3/src/fs-481075.mp3", 34.0, 34.5), 300, 2600), .15, .2)                   # cotton
V = {"a-thud": lay((P(thud(70, 700)), .7), (P(thud(70, 600), -4), .77), (P(clo, -17), .55)),
 "b-thud-sand": lay((P(thud(70, 600)), .7), (P(sand(80, 1200), -5), .75), (P(clo, -17), .55)),
 "c-sand": lay((P(sand(60, 900)), .7), (P(clo, -15), .55)),
 "d-elbow": lay((P(elb(8.45, 80, 500)), .7), (P(elb(4.5, 80, 450), -4), .78), (P(clo, -17), .55)),
 "e-elbow-cloth": lay((P(elb(8.45, 80, 500)), .7), (P(sand(120, 1500), -6), .74), (P(clo, -12), .55), (P(clo[::-1], -14), .95)),
 "f-thud-cloth": lay((P(thud(60, 450)), .7), (P(thud(60, 400), -5), .79), (P(clo, -10), .55), (P(clo[::-1], -13), 1.0))}
for n, x in V.items():
    x = room(np.r_[x, np.zeros(SR // 5)], -14); x = x if x.ndim == 1 else x.mean(1); sf.write(f"cuts-knees/{n}.wav", x / abs(x).max() * .5, SR, subtype="PCM_24"); e = [20 * np.log10(np.sqrt((x[i:i + 2400] ** 2).mean()) / abs(x).max() + 1e-9) for i in range(0, 72000, 2400)]; print(n, " ".join("%.0f" % v for v in e))
