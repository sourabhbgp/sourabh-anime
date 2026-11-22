"""Scene 1 step 2 prep: register every Codex edit onto its key plate (scale + shift on the background outside the
changed zone) and cut a tight difference matte inside the zone (everything outside = the key's pixels).
Writes r/<name>.png (registered edit) and m/<name>.png (alpha). Run: ../H/py s1prep.py [names...]"""
import sys
import numpy as np
import s1lib as L

# name: (edit file, key frame, zone x0,y0,x1,y1, exclude boxes, thr)
JOBS = {
 "p02a-lift1": ("hands/p02a-lift1.png", "S1-02a", (300, 580, 490, 790), [(412, 550, 520, 676), (225, 515, 340, 655)], 45),
 "p02a-lift2": ("hands/p02a-lift2.png", "S1-02a", (300, 580, 490, 790), [(412, 550, 520, 676), (225, 515, 340, 655)], 45),
 "p02b-low1": ("hands/p02b-low1.png", "S1-02b", (330, 600, 660, 1340), [(300, 540, 388, 720)], 22),
 "p02b-low2": ("hands/p02b-low2.png", "S1-02b", (330, 600, 660, 1340), [(300, 540, 388, 720)], 22),
 "p03a-pre": ("hands/p03a-pre.png", "S1-03a", (320, 980, 740, 1672), [], 45),
 "p03-i1h": ("hands/p03-i1.png", "S1-03a", (320, 1000, 740, 1672), [], 45),
 "p03-i1f": ("hands/p03-i1.png", "S1-03a", (500, 670, 625, 810), [], 12),
 "p03-i2h": ("hands/p03-i2.png", "S1-03b", (320, 980, 760, 1672), [], 45),
 "p03-i2f": ("hands/p03-i2.png", "S1-03b", (500, 670, 625, 810), [], 12),
 "p04-e1": ("hands/p04-e1.png", "S1-04", (0, 690, 580, 1420), [(330, 690, 580, 975)], 45),
 "p04-em": ("hands/p04-em.png", "S1-04", (0, 690, 580, 1420), [(330, 690, 580, 975)], 45),
 "p04-e2": ("hands/p04-e2.png", "S1-04", (0, 690, 580, 1420), [(330, 690, 580, 975)], 45),
 "p05-high": ("hands/p05-high.png", "S1-05", (330, 30, 780, 390), [(700, 150, 780, 390)], 45),
 "p05-mid": ("hands/p05-mid.png", "S1-05", (330, 30, 780, 390), [(700, 150, 780, 390)], 45),
 "p05-back": ("hands/p05-back.png", "S1-05", (330, 940, 900, 1230), [], 45),
 "p06-g1": ("hands/p06-g1.png", "S1-06b", (300, 30, 941, 430), [(290, 285, 520, 560)], 45),
 "p06-g2b": ("hands/p06-g2b.png", "S1-06b", (300, 30, 941, 520), [(290, 285, 520, 560)], 45),
}

def run(names):
  for n in names:
      src, key, zone, excl, thr = JOBS[n]
      K = L.frame(key)
      E = L.register(L.rgb(src), K, zone)
      m = L.diffmask(E, K, zone, thr=thr, exclude=excl, keep_largest=3, close=15, grow=9 if thr > 30 else 5, feather=3.0)
      L.save(E, f"r/{n}.png")
      L.save_mask(m, f"m/{n}.png")
      ys, xs = np.nonzero(m > 0.5)
      print(n, "mask bbox", (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None,
            "outside diff", round(float(np.abs(E - K).max(2)[m < 0.01].mean()), 2))


if __name__ == "__main__":
    run(sys.argv[1:] or list(JOBS))
