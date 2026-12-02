"""Agent B: plates, patch zones, timelines for shots 02, 04, 05, 07 (plate pixels, 941x1672)."""
SHOT = {"02": (1.7, 5.53), "04": (11.77, 15.47), "05": (15.47, 19.93), "07": (22.83, 28.0)}
PLATE = {"02": "02a", "04": "04a", "05": "05a", "07": "07a"}
BASE = {"07": "base.png"}   # fix round 1: 07a with the boy's dabba on the gamchha, gold eye, warm tube (shots/07/base.png)

M02 = [[555, 762, 700, 830], [555, 830, 625, 852]]         # bully mouth, below the nose tip
M04 = [[540, 692, 715, 795]]
PATCHES = {
    "02": {**{m: {"zone": M02, "kw": {"full": True}} for m in ["m-slight", "m-aa", "m-o", "m-ee"]},
           "bully-blink": {"zone": [[518, 700, 702, 780]], "kw": {"thr": 12}},
           "boy-blink": {"zone": [[240, 760, 372, 812]]}},
    "04": {**{m: {"zone": M04, "kw": {"full": True}} for m in ["m-slight", "m-aa", "m-o", "m-ee", "m-mb"]},
           "bully-blink": {"zone": [[495, 612, 745, 690]], "kw": {"thr": 12}},
           "bully-half": {"zone": [[495, 612, 745, 690]], "kw": {"thr": 12}},
           "boy-blink": {"zone": [[0, 955, 292, 1035]]}},
    "05": {},
    "07": {},
}
TIMELINE = {}

# ---- zones for shots 05 and 07
BODY05 = [[450, 500, 941, 893], [450, 893, 660, 1012], [860, 893, 941, 1012], [430, 830, 450, 1012]]   # big boy, tiffin stack excluded
HAND05 = [[0, 820, 420, 990]]
HAND02 = [[0, 803, 470, 925], [0, 925, 320, 965], [160, 965, 320, 1000]]   # arm + the old hand spot; tin pile stays plate
PATCHES["02"].update({h: {"zone": HAND02, "kw": {"edge": True}} for h in ["h1", "h2", "h3"]})
PATCHES["02"]["h4"] = {"zone": [[150, 860, 330, 1000]], "src": "h4b"}
PATCHES["05"] = {"laugh-half": {"zone": [[655, 660, 778, 748]], "kw": {"full": True}},
                 "laugh-closed": {"zone": [[655, 660, 778, 748]], "kw": {"full": True}},
                 "boy-blink": {"zone": [[195, 790, 325, 840]]},
                 **{t: {"zone": BODY05, "kw": {"edge": True}} for t in ["t1", "t2", "t4"]},
                 **{h: {"zone": HAND05, "kw": {"edge": True}} for h in ["h1", "h2", "h3"]}}
PATCHES["07"] = {"g-bob": {"zone": [[385, 680, 941, 1012]]}, "g-laugh": {"zone": [[385, 680, 941, 1012]]},
                 "g-after": {"zone": [[385, 680, 941, 1012]]},
                 "boy-blink": {"zone": [[112, 772, 226, 812]], "kw": {"thr": 14}},
                 "h-down": {"zone": [[80, 812, 268, 908]]}, "h-mid": {"zone": [[80, 812, 268, 908]]}}


def merge(shot, tracks):
    """tracks: list of [(t, patch or None), ...]; returns [(t, [patches])] on frame-snapped times, deduped."""
    start = SHOT[shot][0]
    ev = sorted({round(t * 30) / 30 for tr in tracks for t, _ in tr} | {round(start * 30) / 30})
    out = []
    for t in ev:
        cur = []
        for tr in tracks:
            act = [p for tt, p in tr if round(tt * 30) / 30 <= t + 1e-9]
            if act and act[-1]:
                cur.extend(act[-1] if isinstance(act[-1], tuple) else [act[-1]])
        if not out or out[-1][1] != cur:
            out.append((t, cur))
    out[0] = (start, out[0][1])
    return out


# ---- fix round 1 (2026-12-02): small smug mouths, arm-only bite patches, 05 turn at constant size, 07 base
for sh in ["02", "04"]:
    PATCHES[sh]["m-aa"]["src"] = "m-aa21"        # half-size "aa": short opening, sliver of teeth, no tongue
    PATCHES[sh]["m-ee"]["src"] = "m-ee21"        # one-sided teeth smirk
for h in ["h1", "h2", "h3", "pk1", "pk2", "arm-fill"]:
    PATCHES["02"][h] = {"made": True}            # armpatch.py / fix02fill.py (copied from shots/02/pa)
PATCHES["02"]["h4"] = {"zone": [[228, 872, 312, 966]], "src": "h4b"}
for t in ["k1", "settle3", "settle5", "i1a", "i2b", "i3a", "i4a", "t5a"]:
    PATCHES["05"][t] = {"made": True}            # make05.py
for k in ["t1", "t2", "t4"]:
    PATCHES["05"].pop(k)
PATCHES["07"] = {"g-bob": {"zone": [[385, 680, 941, 1012]]}, "g-laugh": {"zone": [[385, 680, 941, 1012]]},
                 "boy-blink": {"zone": [[112, 772, 226, 812]], "kw": {"thr": 14}, "src": "boy-blink3a"},
                 "h-down": {"made": True}, "h-mid": {"made": True}}   # make07.py (food locked outside the hand)

S, A, O, E, C, MB = "m-slight", "m-aa", "m-o", "m-ee", None, "m-mb"
F = "arm-fill"
TIMELINE["02"] = merge("02", [
    # boy eats once before the line (arm-only patches over one shared fill), then picks at the tin about 4.6
    [(1.70, None), (2.10, (F, "h1")), (2.267, (F, "h2")), (2.533, (F, "h3")), (2.70, "h4"),
     (4.60, (F, "pk1")), (4.80, (F, "h3")), (4.90, (F, "pk2"))],
    [(1.70, None), (4.10, "boy-blink"), (4.20, None)],
    [(1.70, None), (2.933, "bully-blink"), (3.033, None)],
    # BULLY line 1 "A-bey... te-ra khaa-na ja-la hu-": aa only on A, khaa, ja, la; every shape held 3+ frames
    [(1.70, C), (3.30, A), (3.533, C), (3.633, E), (3.833, S), (3.933, C), (4.433, E), (4.533, S), (4.733, A),
     (4.90, S), (5.033, A), (5.167, S), (5.267, A), (5.433, O)],
])
TIMELINE["04"] = merge("04", [
    [(11.77, None), (11.933, "bully-half"), (12.00, "bully-blink"), (12.133, "bully-half"), (12.20, None)],
    [(11.77, None), (14.033, "boy-blink"), (14.133, None)],
    # BULLY line 2 "Toh te-ri mu-mmy ka khaa-na... ba-hut be-kaar ho-ga": aa only on khaa, kaar, ga; 3+ frames each
    [(11.77, C), (12.30, O), (12.50, C), (12.633, E), (12.80, S), (12.967, O), (13.10, MB), (13.20, E), (13.333, S),
     (13.533, A), (13.733, S), (14.033, C), (14.133, S), (14.40, O), (14.567, MB), (14.667, E), (14.80, A),
     (14.967, C), (15.067, O), (15.233, A), (15.367, S)],
])
H, W, G = "laugh-half", None, "laugh-closed"   # W = the plate's wide head-back laugh
TIMELINE["05"] = merge("05", [
    # half mouth under the tail of "hoga", laugh on the stem peaks 16.07 16.27 16.52 16.77 17.03 held to 17.4,
    # then the turn over 0.8 s (4 in-betweens, same body size), then a small settle (whole figure down 3 then 5 px)
    [(15.47, H), (15.633, G), (15.833, H), (15.967, W), (16.133, H), (16.233, W), (16.40, G), (16.50, W), (16.667, H),
     (16.767, W), (16.933, H), (17.033, W), (17.20, H), (17.30, G),
     (17.40, "i1a"), (17.60, "i2b"), (17.80, "i3a"), (18.00, "i4a"), (18.20, "t5a"),
     (18.433, ("t5a", "settle3")), (18.60, ("t5a", "settle5"))],
    # 2 or 3 background kids shake with the laugh (only while the bully is in the laugh pose: they sit behind him)
    [(15.47, None), (16.667, "k1"), (16.767, None), (16.933, "k1"), (17.033, None), (17.20, "k1"), (17.30, None)],
    # the boy eats on: chin-to-mouth from 17.4
    [(15.47, None), (17.40, "h1"), (17.533, "h2"), (17.867, "h1"), (18.00, "h3")],
    [(15.47, None), (19.30, "boy-blink"), (19.40, None)],
])
TIMELINE["07"] = merge("07", [
    [(22.83, None), (23.30, "h-mid"), (23.433, "h-down"), (24.40, "h-mid"), (24.533, None)],
    [(22.83, None), (26.40, "boy-blink"), (26.50, None)],
    # heads dip in, laugh burst on the SFX, back to the plate through g-bob (two-step settle, no grin at camera)
    [(22.83, None), (23.80, "g-bob"), (24.20, None), (25.133, "g-laugh"), (25.90, "g-bob"), (26.40, None)],
])


# ---- fix round 2 (2026-12-02): eyes down + lid in the wides, taller 02 mouths + a lean on "jala", 04 sneer + blur +
# torn paratha, 05 natural partial turn from ONE key with a tight figure matte + kids bob, 07 boy layer + 3 heads
BASE["07"] = "raw/base-warm.png"          # post.warm07(raw/base-r1.png): the tube warm like 02/04/05
POST = {"04": "post04"}                  # post.py: the foreground boy softened like a focus blur, every drawing
for sh in ["02", "05", "07"]:
    for k in ["eyes-down", "lid"]:
        PATCHES[sh][k] = {"made": True}    # make_r2a.py
PATCHES["02"]["m-aa"]["src"] = "m-aa3a"    # taller "aa": dark inside, upper teeth, lower lip down
PATCHES["02"]["blinkd"] = {"zone": [[222, 726, 382, 818]], "kw": {"full": True, "thr": 14, "grow": 4, "feather": 2}}
PATCHES["05"]["blinkd"] = {"zone": [[182, 745, 338, 848]], "kw": {"full": True, "thr": 14, "grow": 4, "feather": 2}}
PATCHES["07"]["blinkd"] = {"zone": [[100, 760, 216, 812]], "kw": {"full": True, "thr": 14, "grow": 4, "feather": 2}}
for k in ["L1", "L2", "L3", "Kaa", "Kslight", "Ko"]:
    PATCHES["02"][k] = {"zone": [[430, 540, 941, 905]], "kw": {"thr": 20, "grow": 5, "feather": 3, "edge": True}}
PATCHES["04"]["m-sneer"] = {"zone": M04, "kw": {"full": True}, "src": "sneera"}
PATCHES["04"]["m-sneer2"] = {"zone": M04, "kw": {"full": True}, "src": "sneer2a"}
PATCHES["04"]["torn"] = {"zone": [[30, 1330, 330, 1480]], "src": "torna", "kw": {"thr": 18, "grow": 4, "feather": 2}}
for k in ["i0", "j1", "j2", "j3", "T", "Td3", "kb1", "kb2"]:
    PATCHES["05"][k] = {"made": True}      # make05v3.py, kids05.py
PATCHES["07"]["h-low"] = {"made": True}    # make07.py (food locked)
HEADS07 = [[640, 680, 875, 870], [830, 690, 941, 815]]     # the bully, the spiky boy behind him, the turban boy
PATCHES["07"]["g-bob"] = {"zone": HEADS07, "kw": {"thr": 18, "grow": 5, "feather": 3}}
PATCHES["07"]["g-laugh"] = {"zone": HEADS07, "kw": {"thr": 18, "grow": 5, "feather": 3}}

TIMELINE["02"] = merge("02", [
    # the boy: eats once before the line, then a pick at the tin (arm-only patches over one shared fill)
    [(1.70, None), (2.10, (F, "h1")), (2.267, (F, "h2")), (2.533, (F, "h3")), (2.70, "h4"),
     (4.60, (F, "pk1")), (4.80, (F, "h3")), (4.90, (F, "pk2"))],
    [(1.70, "lid")],
    [(1.70, "eyes-down")],                                  # eyes on his food in every drawing
    [(1.70, None), (4.10, "blinkd"), (4.20, None)],
    [(1.70, None), (2.933, "bully-blink"), (3.033, None)],
    # BULLY line 1, shapes 2 frames ahead of the voice, taller "aa" on A(bey), khaa, ja, la; the lean on
    # "khaana jala" (L1 L2 L3 in-betweens, L3 a small overshoot) settling into the lean key K with its own mouths
    [(1.70, C), (3.233, A), (3.433, S), (3.567, E), (3.767, S), (3.867, C), (4.40, E), (4.50, S),
     (4.667, "L1"), (4.80, "L2"), (4.90, "L3"), (5.033, "Kaa"), (5.167, "Kslight"), (5.267, "Kaa"), (5.40, "Ko")],
])
TIMELINE["04"] = merge("04", [
    [(11.77, None), (11.933, "bully-half"), (12.00, "bully-blink"), (12.133, "bully-half"), (12.20, None)],
    [(11.77, "torn")],
    [(11.77, None), (14.033, "boy-blink"), (14.133, None)],
    # BULLY line 2: one small O on "Toh" only; smug sneers on mu, hut, ho (small) and kaar, ga (wide)
    [(11.77, C), (12.30, O), (12.50, C), (12.633, E), (12.80, S), (12.967, "m-sneer2"), (13.10, MB), (13.20, E),
     (13.333, S), (13.533, A), (13.733, S), (14.033, C), (14.133, S), (14.40, "m-sneer2"), (14.567, MB), (14.667, E),
     (14.80, "m-sneer"), (14.967, C), (15.067, "m-sneer2"), (15.233, "m-sneer"), (15.367, "m-sneer2")],
])
TIMELINE["05"] = merge("05", [
    [(15.47, "lid")],
    # 3 background kids bob with the laugh (their own silhouettes only; wall and board never move)
    [(15.47, None), (15.967, "kb1"), (16.10, None), (16.20, "kb2"), (16.30, None), (16.433, "kb1"), (16.533, None),
     (16.667, "kb2"), (16.767, None), (16.90, "kb1"), (17.033, None), (17.20, "kb2"), (17.30, None), (17.633, "kb1"),
     (17.733, None), (18.033, "kb2"), (18.167, None)],
    # the bully: half mouth under "hoga", closed grin, laugh opens 15.83 on the stem peaks, closed by 17.03; head
    # comes down (i0), the turn j1 j2 j3 to the key T (hips, knees, feet turn with him), shoulders shake twice
    [(15.47, H), (15.60, G), (15.833, H), (15.967, W), (16.10, H), (16.20, W), (16.30, H), (16.433, W), (16.533, H),
     (16.667, W), (16.767, H), (16.90, W), (17.033, G), (17.133, "i0"), (17.30, "j1"), (17.467, "j2"),
     (17.633, "j3"), (17.80, "T"), (18.033, "Td3"), (18.167, "T"), (18.333, "Td3"), (18.50, "T")],
    [(15.47, None), (17.40, "h1"), (17.533, "h2"), (17.867, "h1"), (18.033, "h3")],
    [(15.47, "eyes-down")],
    [(15.47, None), (19.30, "blinkd"), (19.40, None)],
])
TIMELINE["07"] = merge("07", [
    # the group: only 3 heads move (dip in, laugh burst on the SFX, settle in two steps)
    [(22.83, None), (23.80, "g-bob"), (24.20, None), (25.133, "g-laugh"), (25.90, "g-bob"), (26.40, None)],
    # the boy, his own layer: hand from the box to his mouth once (2 in-betweens), then still
    [(22.83, "h-down"), (23.90, "h-low"), (24.067, "h-mid"), (24.267, None)],
    [(22.83, "lid")],
    [(22.83, "eyes-down")],
    [(22.83, None), (26.90, "blinkd"), (27.00, None)],
])
# lean key: ONE figure patch (K from raw/leanb.png) + mouth-only patches cut against it, so his hair and face stay
# identical across Kaa / Kslight / Ko (separate Codex outputs drifted in hair colour)
PATCHES["02"]["K"] = {"zone": [[430, 540, 941, 905]], "src": "leanb", "kw": {"thr": 20, "grow": 5, "feather": 3, "edge": True}}
for k, src in [("Kma", "Kaa"), ("Kms", "Kslight"), ("Kmo", "Ko")]:
    PATCHES["02"][k] = {"zone": [[522, 770, 606, 850]], "src": src, "vs": "raw/ref-K.png", "kw": {"full": True, "feather": 3}}
for old, new in [("Kaa", ("K", "Kma")), ("Kslight", ("K", "Kms")), ("Ko", ("K", "Kmo"))]:
    TIMELINE["02"] = [(t, [q for p in ps for q in (new if p == old else (p,))]) for t, ps in TIMELINE["02"]]
PATCHES["07"]["g-bob"] = {"made": True}     # make07g.py: head-only edits of 3 kids, kids in front stay the base's
PATCHES["07"]["g-laugh"] = {"made": True}


# ---- fix round 3 (2026-12-02, Sourabh's notes on v3 + the v3 visual review)
# 02: the boy's face and hair back to the plate (no eyes-down patch); his blink is the v2 plate-face blink
TIMELINE["02"] = [(t, [{"blinkd": "boy-blink"}.get(p, p) for p in ps if p != "eyes-down"]) for t, ps in TIMELINE["02"]]
# 07: the hand comes back down from his mouth by 25.0 through the same in-betweens, then stays down
TIMELINE["07"] = merge("07", [
    [(22.83, None), (23.80, "g-bob"), (24.20, None), (25.133, "g-laugh"), (25.90, "g-bob"), (26.40, None)],
    [(22.83, "h-down"), (23.90, "h-low"), (24.067, "h-mid"), (24.267, None),
     (24.633, "h-mid"), (24.80, "h-low"), (24.967, "h-down")],
    [(22.83, "lid")],
    [(22.83, "eyes-down")],
    [(22.83, None), (26.90, "blinkd"), (27.00, None)],
])
# 04: eyes down-left at the boy in every drawing (raw/eyesLb.png: pupils in the picture-left corners, lids half down;
# head locked); the off-model O (and its cheek mark) replaced by the medium open "aa"; the bared-teeth sneer on
# "kaar" and "ga" replaced by a relaxed smug open smirk (raw/smirka.png); blink straight from the half-lidded eyes
PATCHES["04"]["eyesL"] = {"zone": [[495, 612, 745, 690]], "src": "eyesLb", "kw": {"thr": 12}}
PATCHES["04"]["m-smirk"] = {"zone": M04, "kw": {"full": True}, "src": "smirka"}
_sw = {"m-o": "m-aa", "m-sneer": "m-smirk"}
TIMELINE["04"] = merge("04", [
    [(11.77, "eyesL")],
    [(11.77, None), (12.00, "bully-blink"), (12.167, None)],
    [(11.77, "torn")],
    [(11.77, None), (14.033, "boy-blink"), (14.133, None)],
    [(11.77, C), (12.30, A), (12.50, C), (12.633, E), (12.80, S), (12.967, "m-sneer2"), (13.10, MB), (13.20, E),
     (13.333, S), (13.533, A), (13.733, S), (14.033, C), (14.133, S), (14.40, "m-sneer2"), (14.567, MB), (14.667, E),
     (14.80, "m-smirk"), (14.967, C), (15.067, "m-sneer2"), (15.233, "m-smirk"), (15.367, "m-sneer2")],
])
# 05: NO turn (Sourabh): head-back laugh 15.83 to 17.03 (the plate pose), the head comes down level facing front
# (i0), then smug OPEN eyes on the same grin (eyes-only patch over i0, raw/smugb.png, cut against raw/ref-i0.png so
# the head cannot shift), held to the end with one blink (i0's squeezed eyes). The background kids stay the plate
# (no kb patches: their paste boxes showed). Legs never move (every bully patch is head only, y < 800).
PATCHES["05"]["smug"] = {"zone": [[625, 640, 815, 725]], "src": "smugb", "vs": "raw/ref-i0.png",
                         "kw": {"thr": 14, "grow": 5, "feather": 3}}
TIMELINE["05"] = merge("05", [
    [(15.47, "lid")],
    [(15.47, H), (15.60, G), (15.833, H), (15.967, W), (16.10, H), (16.20, W), (16.30, H), (16.433, W), (16.533, H),
     (16.667, W), (16.767, H), (16.90, W), (17.033, G), (17.133, "i0"), (17.30, ("i0", "smug")),
     (18.80, "i0"), (18.90, ("i0", "smug"))],
    [(15.47, None), (17.40, "h1"), (17.533, "h2"), (17.867, "h1"), (18.033, "h3")],
    [(15.47, "eyes-down")],
    [(15.47, None), (19.30, "blinkd"), (19.40, None)],
])
