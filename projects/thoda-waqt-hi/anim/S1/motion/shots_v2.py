"""Scene 1 motion v2 settings (2026-11-16, Sourabh on v1: "I still can't see the wind; I can't see the hair moving.
Whatever we have, make it twice").

v2 = v1 (shots.build_v1) with:
- every travel doubled: leaves (LEAF_AMP 5.5 -> 11), her hair and hem, her skirt (Flutter amps x2);
- the flutter faster, about the 'steady' row of the hair-wind table (layers.TEMPO, set by the builder);
- HIS hair as a new cut-out layer on every plate where it is seen (close-ups, wides, the kneel, the final shot):
  wet hair, so the outer strands and tips move most, the mass a little (MASS), roots pinned at the crown, the face
  (eyes, brows, nose, mouth, ears) never moves: the weight is 0 on FEATURES (+ a 12 px feathered margin).
- one fill per plate behind all its moving cloth/hair, and a composite that keeps whatever is already in the frame
  (the leaves' motion) outside the filled zone (Flutter2).

FEATURES are the visible face features per plate (plate px). They replace v1's face boxes in the v2 checks, because
some v1 boxes sit on the fringe (S1-01, S1-02a, S1-06a) or not on the head at all (S1-07b, S1-07c).
"""
import math
import numpy as np
from scipy import ndimage as nd
import layers as L
import shots as S

GAIN = 2.0              # Sourabh: "make it twice"
MASS = 0.30             # wet hair: the inner mass moves 30% of the outer strands

# his hair: poly (rough hair region; the person matte gives the real outline), root (crown), r0/r1 (radius where
# the hair starts to be free / is fully free), amp (outer strand travel at full gust, plate px, already v2;
# the small heads in the wides get more plate px so the tips still read at phone size),
# excl (ears, skin inside the poly), lum (hair by darkness, when the person matte covers the whole frame)
HIS_HAIR = {
    "S1-01": dict(poly=[(180, 500), (183, 470), (208, 452), (255, 449), (292, 460), (306, 492), (300, 512),
                        (284, 506), (222, 504), (200, 510)],
                  root=(250, 462), r=(12, 60), amp=7.0),
    "S1-02a": dict(poly=[(100, 560), (118, 450), (190, 392), (290, 358), (385, 358), (472, 398), (542, 450),
                         (580, 540), (575, 650), (548, 705), (500, 700), (492, 572), (400, 545), (300, 548),
                         (250, 572), (240, 640), (255, 700), (250, 745), (228, 785), (196, 772), (175, 720),
                         (146, 640)],
                   root=(340, 400), r=(60, 230), amp=15.0,
                   excl=[[(178, 638), (252, 638), (258, 742), (182, 742)]]),
    "S1-03c": dict(poly=[(8, 480), (28, 360), (100, 278), (200, 228), (300, 213), (400, 238), (482, 298),
                         (528, 380), (532, 462), (508, 525), (478, 522), (470, 445), (400, 405), (300, 420),
                         (232, 445), (214, 520), (204, 560), (204, 700), (160, 722), (118, 692), (68, 630),
                         (28, 572)],
                   root=(300, 300), r=(70, 250), amp=15.0,
                   excl=[[(122, 538), (208, 538), (212, 662), (128, 662)]]),
    "S1-04sa": dict(poly=[(58, 560), (78, 430), (158, 338), (258, 292), (372, 288), (462, 328), (542, 398),
                          (592, 478), (592, 580), (562, 622), (518, 622), (500, 542), (400, 502), (300, 505),
                          (225, 530), (213, 600), (228, 700), (240, 800), (200, 822), (168, 782), (118, 702),
                          (78, 640)],
                    root=(330, 370), r=(70, 260), amp=15.0,
                    excl=[[(148, 618), (232, 618), (238, 742), (154, 742)]]),
    "S1-04ea": dict(poly=[(0, 0), (941, 0), (941, 660), (0, 660)], root=(470, -300), r=(320, 900), amp=10.0,
                    lum=70),
    "S1-06a": dict(poly=[(183, 422), (198, 318), (258, 272), (340, 260), (420, 272), (482, 308), (502, 380),
                         (497, 462), (468, 472), (458, 402), (400, 376), (330, 380), (300, 420), (272, 440),
                         (258, 520), (226, 542), (200, 502)],
                   root=(340, 300), r=(30, 160), amp=10.0,
                   excl=[[(252, 438), (308, 438), (308, 512), (252, 512)]]),
    "S1-05ta": dict(poly=[(280, 750), (290, 722), (318, 707), (350, 711), (366, 740), (363, 776), (345, 770),
                          (330, 760), (305, 760), (290, 770)],
                    root=(325, 712), r=(5, 45), amp=8.0),
    "S1-07a": dict(poly=[(316, 362), (328, 318), (370, 298), (422, 302), (458, 338), (468, 400), (458, 452),
                         (420, 452), (398, 420), (378, 398), (356, 380), (330, 378)],
                   root=(405, 318), r=(15, 110), amp=10.0),
    "S1-07b": dict(poly=[(328, 472), (318, 432), (300, 418), (330, 404), (380, 400), (432, 402), (472, 428), (484, 480), (478, 524),
                         (420, 528), (390, 500), (368, 470)],
                   root=(425, 418), r=(15, 100), amp=10.0),
    "S1-07c": dict(poly=[(343, 692), (358, 648), (400, 630), (452, 638), (472, 680), (470, 742), (452, 778),
                         (420, 778), (400, 740), (380, 712)],
                   root=(425, 648), r=(10, 100), amp=10.0),
    "S1-07t": dict(poly=[(310, 882), (322, 848), (355, 834), (388, 848), (398, 886), (392, 918), (370, 918),
                         (355, 896), (334, 902)],
                   root=(360, 848), r=(5, 50), amp=8.0),
    "S1-08b3": dict(poly=[(205, 452), (232, 380), (290, 318), (380, 296), (482, 296), (562, 328), (612, 400),
                          (618, 520), (604, 640), (592, 712), (520, 692), (452, 640), (440, 562), (330, 562),
                          (300, 542), (262, 470)],
                    root=(420, 330), r=(40, 220), amp=10.0,
                    excl=[[(266, 466), (314, 466), (314, 540), (266, 540)]]),
    "S1-08c3": dict(poly=[(178, 422), (228, 318), (330, 248), (450, 232), (560, 248), (622, 320), (642, 450),
                          (632, 600), (602, 692), (520, 652), (440, 642), (300, 622), (262, 600), (252, 500),
                          (202, 472)],
                    root=(430, 285), r=(50, 260), amp=11.0,
                    excl=[[(150, 490), (262, 490), (262, 592), (150, 592)]]),
}
# the final shot's quiet-crying drawings (same framing as S1-08b3/c3): same set geometry, own hair and features
S.V1["S1-08b4q"] = dict(S.V1["S1-08b3"], faces=[(160, 540, 440, 780)])      # rain keepout: his jaw and mouth
S.V1["S1-08c4q"] = dict(S.V1["S1-08c3"], faces=[(170, 590, 460, 790)])
HIS_HAIR["S1-08b4q"] = dict(poly=[(225, 450), (245, 380), (300, 320), (380, 300), (480, 300), (560, 330), (605, 400),
                                  (612, 520), (600, 640), (580, 690), (520, 690), (450, 650), (440, 580), (330, 580),
                                  (310, 560), (275, 500)],
                            root=(420, 330), r=(40, 220), amp=12.0,
                            excl=[[(268, 505), (314, 505), (314, 578), (268, 578)]])
HIS_HAIR["S1-08c4q"] = dict(poly=[(175, 430), (228, 318), (330, 245), (450, 232), (560, 250), (640, 320), (670, 450),
                                  (665, 560), (640, 700), (600, 740), (520, 700), (460, 640), (300, 620), (262, 600),
                                  (250, 500), (200, 470)],
                            root=(430, 285), r=(50, 260), amp=13.0,
                            excl=[[(222, 502), (280, 502), (280, 588), (222, 588)]])
for a, b in (("S1-03d", "S1-03c"), ("S1-04sb", "S1-04sa"), ("S1-04en", "S1-04ea"), ("S1-06b", "S1-06a")):
    HIS_HAIR.setdefault(a, HIS_HAIR[b])

# visible face features (eyes, brows, nose, mouth, ears) per plate: never moves (hair weight 0), checked in v2
FEATURES = {
    "S1-01": [(212, 505, 288, 578)],
    "S1-02a": [(250, 570, 500, 800)],
    "S1-03c": [(220, 450, 480, 710)], "S1-03d": [(220, 440, 480, 700)],
    "S1-04sa": [(220, 530, 500, 810)], "S1-04sb": [(220, 520, 500, 800)],
    "S1-04ea": [(0, 680, 941, 1010), (330, 1000, 620, 1350)], "S1-04en": [(0, 680, 941, 1010), (330, 1000, 620, 1350)],
    "S1-06a": [(320, 390, 460, 510)], "S1-06b": [(320, 390, 460, 510)],
    "S1-05ta": [(305, 762, 355, 795)],
    "S1-07a": [(315, 385, 395, 460)],
    "S1-07b": [(330, 425, 380, 525)],
    "S1-07c": [(320, 690, 395, 790)],
    "S1-07t": [(325, 895, 385, 935)],
    "S1-08b3": [(240, 560, 440, 720)],
    "S1-08c3": [(250, 640, 430, 780)],
    "S1-08b4q": [(290, 560, 440, 720)],      # his jaw, cheek and the quiet-crying mouth (eyes under the fringe)
    "S1-08c4q": [(250, 620, 460, 790)],
}


class Flutter2(L.Flutter):
    """L.Flutter whose composite keeps the current frame (out) outside its filled zone `fm`, so leaves moving next
    to the hair are not reset to the plate; inside fm the hair/cloth uncovers the fill."""

    def __init__(self, alpha, weight, amp, fm, **kw):
        super().__init__(alpha, weight, amp, **kw)
        self.fm = fm

    def apply(self, out, plate, fill, t):
        y0, y1, x0, x1 = self.box
        y1, x1 = min(y1, out.shape[0]), min(x1, out.shape[1])
        dx, dy = self.field(t)
        dx, dy = dx[:y1 - y0, :x1 - x0], dy[:y1 - y0, :x1 - x0]
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        sy, sx = yy - dy, xx - dx
        al = nd.map_coordinates(self.alpha, [sy, sx], order=1, mode="nearest")
        # a pixel that does not move stays exactly as drawn (no fill bleeding into soft hair edges near the face)
        mov = np.clip(np.hypot(dx, dy) / 0.6, 0, 1)
        fm = self.fm[y0:y1, x0:x1]
        o = out[y0:y1, x0:x1]
        for c in range(3):
            lc = nd.map_coordinates(plate[..., c], [sy, sx], order=1, mode="nearest")
            under = o[..., c] * (1 - fm) + fill[y0:y1, x0:x1, c] * fm
            comp = under * (1 - al) + lc * al
            o[..., c] = o[..., c] * (1 - mov) + comp * mov
        out[y0:y1, x0:x1] = o
        return out


def feature_keep(size, boxes, margin=12, feather=6):
    if not boxes:
        return np.zeros((size[1], size[0]), np.float32)
    grown = [S.rect(x0 - margin, y0 - margin, x1 + margin, y1 + margin) for x0, y0, x1, y1 in boxes]
    return np.clip(L.poly_mask(size, grown, feather) * 1.6, 0, 1)


def his_hair(name, pf, person):
    """(alpha, weight, amp) of his hair on this plate."""
    sp = HIS_HAIR[name]
    H, W = pf.shape[:2]
    size = (W, H)
    keep = feature_keep(size, FEATURES.get(name, []))
    if sp.get("excl"):
        keep = np.maximum(keep, np.clip(L.poly_mask(size, sp["excl"], 5) * 1.6, 0, 1))
    region = L.poly_mask(size, [sp["poly"]]) > 0.5
    if sp.get("lum"):
        r, g, b = pf[..., 0], pf[..., 1], pf[..., 2]
        lum = 0.3 * r + 0.59 * g + 0.11 * b
        m = region & ((lum < sp["lum"]) | ((b > r) & (lum < 140)))
        m = nd.binary_closing(m, iterations=2)
    else:
        m = region & (person > 0.4)
    m = S.solid(m, keep_small_above=H)
    hard = m > 0.5
    # weight: free with distance from the crown; outer strands (near the hair outline) fully, the mass MASS
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rx, ry = sp["root"]
    r0, r1 = sp["r"]
    radial = L.smoothstep((np.hypot(xx - rx, yy - ry) - r0) / max(r1 - r0, 1))
    edge_px = max(10.0, sp["amp"] * 2.2)
    d_in = nd.distance_transform_edt(hard)
    edge = np.clip(1 - d_in / edge_px, 0, 1)
    w = radial * (MASS + (1 - MASS) * edge) * hard
    _, (iy, ix) = nd.distance_transform_edt(~hard, return_indices=True)
    w = nd.gaussian_filter(w[iy, ix].astype(np.float32), 2.0)
    w *= 1 - keep                                      # the face never moves
    # where the region is CUT (the person goes on past the poly: forehead, neck) the hair must not move, or the
    # cut edge would open onto the fill (a dark seam); only the real outline against the background is free
    cut = ~(L.poly_mask(size, [sp["poly"]]) > 0.5) & (person > 0.4)
    w *= L.smoothstep(nd.distance_transform_edt(~cut) / 18.0)
    w *= nd.gaussian_filter(region.astype(np.float32), 4) > 0.01   # only around this head
    reach = nd.binary_dilation(hard, iterations=int(sp["amp"] * 2.5 + 6))
    w *= reach
    return m.astype(np.float32), w.astype(np.float32), sp["amp"]


def rebuild(f, fm, gain):
    """A v1 Flutter as a Flutter2 with gain x its travel."""
    return Flutter2(f.alpha, f.weight, f.amp * gain, fm, lift=f.lift, wave=f.wave, sway_y=f.sway_y)


def build_v2(name, plate):
    H, W = plate.shape[:2]
    return add_rain_keep(_build_v2(name, plate), name, (W, H))


def _build_v2(name, plate):
    S.LEAF_AMP = 5.5 * GAIN
    cfg = S.build_v1(name, plate)
    H, W = plate.shape[:2]
    pf = plate.astype(np.float32)
    olds = list(cfg["flutters"])
    if name in ("S1-03c", "S1-03d"):
        olds = []                                     # the pilot's thin edge band is replaced by the full hair layer
    alphas = [f.alpha for f in olds]
    new = []
    if name in HIS_HAIR:
        person = cfg.get("person")
        if person is None:
            person = S.seg(name, (W, H), plate=plate)
        a, w, amp = his_hair(name, pf, person)
        alphas.append(a)
        new.append((a, w, amp))
    if not alphas:
        cfg["face_boxes"] = FEATURES.get(name, cfg.get("face_boxes", []))
        return cfg
    union = np.max(np.stack(alphas), 0)
    fm = nd.gaussian_filter(nd.binary_dilation(union > 0.05, iterations=3).astype(np.float32), 1.0)
    fill = L.fill_behind(pf, fm)
    fl = [rebuild(f, fm, GAIN) for f in olds]
    for a, w, amp in new:
        fl.append(Flutter2(a, w, amp, fm, lift=-0.04, wave=(2.6, 280.0, 1.4), sway_y=0.10))
        cfg["hair_mask"] = a
    cfg["flutters"] = fl
    cfg["fills"] = fill
    if name in FEATURES:
        cfg["face_boxes"] = FEATURES[name]
    return cfg


def add_rain_keep(cfg, name, size):
    """The rain keepout also covers the real face features (v1's boxes miss the mouth and chin on some plates)."""
    if name in FEATURES and cfg.get("keep") is not None:
        grown = [S.rect(x0 - 30, y0 - 30, x1 + 30, y1 + 30) for x0, y0, x1, y1 in FEATURES[name]]
        cfg["keep"] = np.maximum(cfg["keep"], np.clip(L.poly_mask(size, grown, 10) * 1.6, 0, 1))
    return cfg
