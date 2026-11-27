"""Night shots 13-19: tracks of patches -> drawings + seq.json per shot.  python build_night.py [shot ...]"""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from seq import build, lips, words, EP  # noqa: E402

SH = EP / "step2/shots"
FR = lambda s: EP / f"board/frames/S1-{s}.png"


def retime(tr, after, mapping):
    """from `after` on, swap patch names through mapping (for the tilted head in 17)."""
    return [(t, mapping.get(p, p) if t >= after - 1e-6 else p) for t, p in tr]


def s13():
    # fix round 2: procedural shadow lean (lean13.py): l0 = still, l1/l2 = 1/3, 2/3, l3 = full lean (66 px up the floor)
    f = 1 / 30
    body = [(21.9, "l0"), (22.5, "l1"), (22.5 + 2 * f, "l2"), (22.5 + 4 * f, "l3"), (22.5 + 16 * f, "l2"),
            (22.5 + 18 * f, "l1"), (22.5 + 20 * f, "l0")]
    return build("13", FR("13"), [body], SH / "13/p")


def s14():
    # lift on the first rustle (24.4), hover, pull back on the second (25.35)
    foot = [(23.9, "a-flat"), (24.2, "b-heel"), (24.37, None), (24.55, "d-hover"), (25.0, "e-curl"),
            (25.35, None), (25.5, "b-heel"), (25.65, "a-flat")]
    return build("14", FR("14"), [foot], SH / "14/p")


def s15():
    w = words("05-mummy")
    body = [(26.1, "closed"), (26.45, "leanopen")]
    mouth = lips(w, {"closed": "lc-mouth", "slight": None, "open": None, "wide": None, "o": None})
    mouth = [(26.45, "lc-mouth")] + [(t, p) for t, p in mouth if t >= 26.47]
    return build("15", FR("15"), [body, mouth], SH / "15/p")


def s16():
    # fix round 2: arrival = 4 walking poses (arrive16.py: Codex body + the plate's own head pasted at the pose's
    # head position), head x +207, +116, +79, +45 px, landing on the plate at 28.73; his peek via a half-peek.
    w = words("06-kyahua")
    f = 1 / 30
    a = 848 / 30
    mum = [(a, ["mum-a1", "mum-a1-head"]), (a + 5 * f, ["mum-a15", "mum-a15-head"]),
           (a + 8 * f, ["mum-a3", "mum-a3-head"]), (a + 11 * f, ["mum-a4", "mum-a4-head"]), (a + 14 * f, None)]
    boy = [(28.28, None), (28.75, "boypeek2")]
    mouth = lips(w, {"closed": None, "slight": "m-open", "open": "m-open", "wide": "m-wide", "o": "m-o"}, o_words={2})
    return build("16", FR("16"), [mum, boy, mouth], SH / "16/p")


def s16b():
    w = words("07-bathroom")
    mouth = [(30.41, "m-closed")] + lips(w, {"closed": "m-closed", "slight": "m-slight", "open": None,
                                             "wide": "m-ee", "o": "m-o"}, o_words={0})
    eyes = [(30.41, None), (32.42, "e-blink"), (32.55, "e-pleadbrows")]
    return build("16b", FR("16b"), [eyes, mouth], SH / "16b/p")


def s17():
    # fix round 2: her tilt sits in the 4 silent frames between "to" and "aap": her blink on the plate head (mb),
    # the half tilt with eyes closed (t-half), then the tilted head opens on "aap". "o" = smiling o (mouth only).
    w = words("08-lekin")
    f = 1 / 30
    tilt_at = 36.7
    head = [(34.3, None), (tilt_at - 4 * f, "mb"), (tilt_at - 2 * f, "t-half"), (tilt_at, "tilt-closed")]
    mouth = lips(w, {"closed": None, "slight": "m-open", "open": "m-open", "wide": "m-wide", "o": "m-o2"},
                 o_words={4, 5, 7})
    mouth = retime(mouth, tilt_at, {"m-open": "t-open", "m-wide": "t-open", "m-o2": "t-o2"})
    mouth = [(t, (None if tilt_at - 4 * f - 1e-6 <= t < tilt_at - 1e-6 else p)) for t, p in mouth]
    kid = [(34.3, None), (36.1, "k-down2"), (36.7, "k-blink2"), (36.83, None)]
    return build("17", FR("17"), [head, mouth, kid], SH / "17/p")


def s18():
    w = words("09-raat")
    body = [(37.76, ["k-armdown", "k-eyesup"]), (38.6, ["k-armdown", "k-blink"]), (38.73, "k-mid"), (39.0, None)]
    mouth = lips(w, {"closed": None, "slight": "k-slight", "open": "k-open", "wide": "k-open", "o": "k-o"},
                 o_words={3, 4})
    mum = [(37.76, None), (38.3, "m-blink"), (38.43, None), (42.25, "m-smile"), (42.55, ["m-smile", "m-blink"]),
           (42.68, "m-smile")]
    return build("18", FR("18"), [body, mouth, mum], SH / "18/p")


def s19():
    # fix round 2: fingertips enter at the edge 43.10 (h0), hand+wrist (h01), then the reach h1, h12, h2, h23, h3
    # (touch), h4 (half grip), plate = full grip at 43.87, her fingers close (h6) 44.20, held into the fade.
    F = lambda fr: fr / 30
    alone = [(42.95, "alone"), (F(1316), None)]  # h0..h4 are arm-only patches over the alone picture
    hand = [(42.95, None), (F(1293), "h0"), (F(1297), "h01"), (F(1300), "h1"), (F(1302), "h12"), (F(1304), "h2"),
            (F(1307), "h23"), (F(1310), "h3"), (F(1313), "h4"), (F(1316), None), (F(1326), "h6")]
    return build("19", FR("19"), [alone, hand], SH / "19/p")


ALL = {"13": s13, "14": s14, "15": s15, "16": s16, "16b": s16b, "17": s17, "18": s18, "19": s19}
if __name__ == "__main__":
    for s in sys.argv[1:] or ALL:
        ALL[s]()
