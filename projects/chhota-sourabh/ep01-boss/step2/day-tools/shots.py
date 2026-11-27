#!/usr/bin/env python3
"""Day agent shots: 01 02 03 04 05 06 08 09 11 12. Usage: .venv-parler/bin/python shots.py [ids]"""
import sys
from assemble import build, mouth, EP, WK

FR = lambda n: EP / f"board/frames/S1-{n}.png"
P = lambda shot, i: [WK / shot / f"p-{i}.png"]


def seg(t, spans, default="base"):
    """spans: [(t0, t1, state)] -> state at t."""
    for a, b, v in spans:
        if a <= t < b:
            return v
    return default


def blink(t0, half=True):  # half-closed-half, 2 frames each
    d = 2 / 30
    return [(t0, t0 + d, "half"), (t0 + d, t0 + 2 * d, "closed"), (t0 + 2 * d, t0 + 3 * d, "half")] if half else \
        [(t0, t0 + d, "closed")]


def s01():
    L = {"hand": {"up": P("01", "01-pat-up"), "lift": P("01", "01-pat-lift")},
         "eyes": {"half": P("01", "01-eyes-half"), "closed": P("01", "01-eyes-closed")}}
    hand = [(1.04, 1.11, "up"), (1.11, 1.21, "lift"), (1.21, 1.28, "up")]
    eyes = blink(1.38)
    return build("01", FR("01"), L, lambda t: {"hand": seg(t, hand), "eyes": seg(t, eyes)})


def s02():
    L = {"legs": {"fwd": P("02", "02-fwd2"), "back": P("02", "02-back2")}}
    legs = [(1.9, 2.0, "fwd"), (2.1, 2.2, "back")]
    return build("02", FR("02"), L, lambda t: {"legs": seg(t, legs)})


def s03():
    m = {k: P("03", f"03-{k}") for k in ("slight", "o")}
    m["closed"] = P("03", "03-closed2")
    m["aa"] = P("03", "03-aa2")
    m.update({"chin-aa": P("03", "03-chin-aa") + P("03", "03-chinm-aa2"), "chin-closed": P("03", "03-chin-aa") + P("03", "03-chinm-closed"),
              "chin-slight": P("03", "03-chin-aa") + P("03", "03-chinm-slight")})
    L = {"head": m, "feet": {"up": P("03", "03-feet-up2")}}
    V = ["o", "aa", "slight", "slight", "aa", "aa", "o", "aa", "o"]
    feet = [(5.85, 5.95, "up"), (6.03, 6.13, "up")]

    def tl(t):
        h = mouth("02-boss", V, t)
        if t >= 4.84:
            h = {"aa": "chin-aa", "o": "chin-slight", "slight": "chin-slight", "closed": "chin-closed"}[h]
        return {"head": h, "feet": seg(t, feet)}
    return build("03", FR("03"), L, tl)


def s04():
    L = {"face": {"half": P("04", "04-half"), "closed": P("04", "04-closed"), "brow": P("04", "04-brow2"),
                  "down": P("04", "04-brow-down")}}
    face = blink(6.30) + [(6.30 + 3 * 2 / 30, 6.95, "brow"), (6.95, 9, "down")]
    return build("04", FR("04"), L, lambda t: {"face": seg(t, face)})


def s05():
    L = {"pose": {k: P("05", f"05-{k}") for k in ("bounce", "blink")}}
    L["pose"].update({k: [WK / "05" / f"p-05-r{k}-full.png"] for k in ("s03", "s04", "s08", "s10", "s11")})
    pose = [(7.43, 7.53, ("05a", "s03")), (7.53, 7.63, ("05a", "s04")), (7.63, 7.72, ("05", "s08")),
            (7.72, 7.86, ("05", "s10")), (7.86, 7.96, ("05", "s11")), (7.96, 8.30, ("05", "base")),
            (8.30, 8.43, ("05", "bounce")), (8.43, 8.52, ("05", "base")), (8.52, 8.59, ("05", "blink"))]

    def tl(t):
        pl, st = seg(t, pose, default=("05a", "base") if t < 7.5 else ("05", "base"))
        return {"_plate": pl, "pose": st}
    return build("05", FR("05a"), L, tl, plates={"05a": FR("05a"), "05": FR("05")})


def s06():
    L = {"mum": {"up": P("06", "06-eyes-up")}, "thumb": {"scroll": P("06", "06-thumb2")},
         "boy": {"tilt": P("06", "06-head-tilt")}}
    return build("06", FR("06"), L, lambda t: {
        "mum": seg(t, [(0, 9.30, "up")]), "thumb": seg(t, [(9.50, 9.63, "scroll"), (9.77, 9.90, "scroll")]),
        "boy": seg(t, [(9.30, 99, "tilt")])})


def s08():
    L = {"mouth": {"closed": P("08", "08-closed"), "slight": P("08", "08-slight"), "o": P("08", "08-o"), "aa": []},
         "arm": {"hip": P("08", "08-arm-hip"), "mid": P("08", "08-arm-mid"), "wag": P("08", "08-wag")},
         "mum": {"closed": P("08", "08-mum-closed"), "smile": P("08", "08-mum-smile")}}
    V = ["o", "aa", "o", "aa", "slight", "aa", "aa", "o", "aa"]
    arm = [(0, 10.38, "hip"), (10.38, 10.50, "mid"), (11.20, 11.33, "wag"), (11.46, 11.60, "wag"),
           (11.95, 12.08, "wag"), (12.20, 12.33, "wag")]
    mum = [(12.85, 12.92, "closed"), (14.10, 99, "smile")]
    return build("08", FR("08"), L, lambda t: {"mouth": mouth("03-phone", V, t), "arm": seg(t, arm), "mum": seg(t, mum)})


def s09():
    plate = EP / "board/plates/S1-09-plate.png"
    L = {"hand": {k: P("09", f"09-{k}") for k in ("a", "b", "c", "d", "de", "e", "f", "g")}}
    hand = [(0, 15.15, "a"), (15.15, 15.38, "b"), (15.38, 15.75, "c"), (15.75, 16.05, "d"), (16.05, 16.25, "de"),
            (16.25, 16.45, "e"), (16.45, 16.80, "f"), (16.80, 99, "g")]
    return build("09", plate, L, lambda t: {"hand": seg(t, hand)})


def s11():
    L = {"mouth": {"closed": P("11", "11-closed"), "slight": P("11", "11-slight"), "o": P("11", "11-o"), "aa": []},
         "palm": {"back": P("11", "11-palm-back")}, "fingers": {"back": P("11", "11-fingers-back")}}
    V = ["slight", "aa", "slight", "slight"]
    return build("11", FR("11"), L, lambda t: {"mouth": mouth("04-biscuit", V, t),
                                                 "palm": seg(t, [(0, 18.45, "back")]),
                                                 "fingers": seg(t, [(19.60, 99, "back")])})


def s12():
    L = {"face": {"closed": P("12", "12-closed"), "press": P("12", "12-press"), "snort": P("12", "12-snort") + P("12", "12-snorteyes")}}
    face = [(20.75, 20.82, "closed"), (20.82, 21.20, "press"), (21.20, 21.45, "snort"), (21.45, 99, "press")]
    return build("12", FR("12"), L, lambda t: {"face": seg(t, face)})


ALL = {"01": s01, "02": s02, "03": s03, "04": s04, "05": s05, "06": s06, "08": s08, "09": s09, "11": s11, "12": s12}
if __name__ == "__main__":
    for i in sys.argv[1:] or ALL:
        ALL[i]()
