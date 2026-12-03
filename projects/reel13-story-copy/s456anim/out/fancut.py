# cut polygons that trim the fan's static (hub) mask back to the real rod and bell, in HD plate px (1440 wide)
def cutpolys(lx, ly, rod, collar, btop, bbot, m=5, W=1440.0, H=2561.0):
    rl, rr = rod; cy0, cl, cr = collar; ty, tl, tr = btop; by, bl, br = bbot
    top, hi = ly - 104, ly - 140
    L = [(lx - 76, top), (lx - 27, top), (lx - 27, hi), (rl - m, hi), (rl - m, cy0 - m), (cl - m, cy0), (tl - m, ty), (bl - m, by), (lx - 76, by)]
    R = [(lx + 76, top), (lx + 27, top), (lx + 27, hi), (rr + m, hi), (rr + m, cy0 - m), (cr + m, cy0), (tr + m, ty), (br + m, by), (lx + 76, by)]
    return [[(x / W, y / H) for x, y in p] for p in (L, R)]
