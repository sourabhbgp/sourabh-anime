"""r14l frame -> r14f (chain) frame, for scene 10 (r14l >= 2800)."""
KEEPJ = [(0, 1575), (1592, 1652), (1749, 1947), (2060, 2153), (2255, 2538), (2553, 3146), (3197, 3272), (3287, 4093), (4105, 10**9)]
KEEPI = [(0, 500), (528, 553), (881, 1235), (1276, 1306), (1327, 1496), (1557, 10**9)]


def walk(keep, f):
    acc = 0
    for a, b in keep:
        n = b - a
        if f < acc + n:
            return a + (f - acc)
        acc += n
    raise ValueError(f)


def l_to_f(fl):
    assert fl >= 1720
    fj = fl - 85
    fi = walk(KEEPJ, fj)
    fh = walk(KEEPI, fi)
    assert fh >= 2812
    fg = fh - 135
    return fg + 57 if fg >= 3720 else fg


if __name__ == "__main__":
    import sys
    for x in sys.argv[1:]:
        print(x, l_to_f(int(x)))
