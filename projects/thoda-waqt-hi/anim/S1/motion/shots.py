"""Per-shot motion settings for the Scene 1 pilot (S1-01, S1-03c/d, S1-07t). Coordinates are plate px (941 x 1672).

Each plate gets: mattes (what hides the far and mid rain), keepouts (faces: no rain, no warp), the wet ground (rings),
drips, flutters (hair, hem) and the rain geometry. Built once per plate by build(name, plate_rgb).
"""
import math
import numpy as np
from scipy import ndimage as nd
import layers as L

# ---------------------------------------------------------------- S1-01: over her shoulder, him at his gate
HER_01 = [  # hair, jacket, arm, skirt (silhouette)
    (497, 522), (525, 468), (560, 400), (585, 348), (625, 322), (685, 314), (735, 332), (766, 380), (776, 460),
    (772, 560), (770, 600), (800, 620), (812, 650), (822, 640), (855, 652), (852, 722), (812, 795), (790, 850),
    (782, 940), (782, 1010), (790, 1200), (782, 1342), (760, 1352), (700, 1364), (640, 1364), (560, 1347),
    (480, 1302), (410, 1245), (397, 1215), (430, 1180), (480, 1100), (530, 1000), (538, 942), (510, 890),
    (500, 800), (505, 700), (520, 622), (555, 585), (530, 558), (500, 545)]
HER_LEGS_01 = [(580, 1355), (682, 1355), (672, 1440), (700, 1515), (712, 1555), (645, 1592), (553, 1592),
               (548, 1550), (575, 1450)]
UMBRELLA_01 = [(328, 356), (380, 300), (450, 230), (560, 150), (700, 95), (800, 66), (832, 38), (941, 72),
               (941, 412), (870, 404), (790, 404), (690, 400), (600, 400), (550, 405), (480, 402), (430, 382),
               (390, 366)]
SHAFT_01 = [(812, 400), (833, 400), (833, 650), (812, 650)]
HIM_01 = [(190, 500), (200, 470), (240, 460), (287, 470), (300, 500), (295, 560), (278, 598), (330, 610),
          (348, 640), (357, 745), (360, 940), (345, 955), (330, 1030), (305, 1045), (300, 1200), (362, 1262),
          (272, 1274), (238, 1270), (182, 1282), (175, 1252), (200, 1200), (190, 1040), (172, 1030), (163, 950),
          (138, 920), (138, 742), (150, 630), (200, 600), (213, 570)]
HAIR_01 = [(490, 525), (520, 465), (556, 398), (585, 342), (625, 318), (690, 310), (738, 328), (770, 380),
           (782, 460), (778, 565), (760, 586), (722, 598), (692, 614), (660, 644), (600, 652), (575, 640),
           (556, 602), (528, 565), (494, 550)]
SKIRT_01 = [(388, 1120), (440, 1090), (530, 1060), (640, 1060), (790, 1060), (796, 1200), (788, 1350),
            (760, 1360), (700, 1372), (640, 1372), (560, 1355), (478, 1310), (405, 1252), (388, 1215)]
GROUND_01 = [(0, 1232), (260, 1162), (500, 1080), (790, 935), (941, 822), (941, 1672), (0, 1672)]

# ---------------------------------------------------------------- S1-03c / S1-03d: his close-up
HIM_03 = [(0, 900), (60, 850), (140, 810), (170, 742), (150, 702), (90, 662), (28, 592), (12, 500), (28, 400),
          (70, 328), (130, 278), (200, 238), (280, 218), (360, 232), (432, 268), (482, 318), (518, 380),
          (528, 452), (508, 500), (472, 522), (464, 600), (447, 660), (412, 714), (382, 732), (377, 840),
          (440, 935), (530, 965), (566, 1060), (602, 1250), (634, 1440), (627, 1672), (0, 1672)]
FACE_03 = (345, 590, 140, 175)          # ellipse (cx, cy, rx, ry): brows, eyes, nose, mouth, chin
LANE_03 = [(612, 1330), (640, 1270), (700, 1120), (752, 1000), (800, 905), (941, 865), (941, 1672), (598, 1672)]

# ---------------------------------------------------------------- S1-07t: top view, him kneeling
HIM_07T = [(258, 1000), (262, 910), (310, 895), (318, 850), (355, 836), (394, 860), (392, 905), (386, 985),
           (396, 1050), (416, 1100), (442, 1130), (447, 1166), (420, 1178), (380, 1172), (330, 1197), (290, 1193),
           (268, 1172), (243, 1167), (238, 1110), (254, 1080)]
ROAD_07T = [(0, 1342), (232, 1132), (420, 945), (562, 792), (702, 652), (852, 442), (900, 322), (941, 300),
            (941, 1672), (0, 1672)]
SPLASH = 24.57
# eyes, brows, nose, mouth per plate (x0, y0, x1, y1): no rain, no warp, no drip ever touches these (checks too)
FACE_BOXES = {"S1-01": [(205, 470, 290, 575)],
              "S1-03c": [(230, 440, 480, 545), (330, 540, 440, 670)],
              "S1-03d": [(230, 430, 480, 535), (330, 530, 440, 660)]}


def face_keep(size, name, ellipse, feather):
    """Keepout 0..1: the face ellipse plus every face box grown by 30 px, fully 1 on the boxes themselves."""
    m = L.ellipse_mask(size, *ellipse, feather)
    grown = [[(x0 - 30, y0 - 30), (x1 + 30, y0 - 30), (x1 + 30, y1 + 30), (x0 - 30, y1 + 30)]
             for x0, y0, x1, y1 in FACE_BOXES[name]]
    return np.maximum(m, np.clip(L.poly_mask(size, grown, 10) * 1.6, 0, 1))                           # the knee splash (audio beat): ripples spread from his knees


def solid(m, keep_small_above=None):
    """A layer mask without holes or stray specks: closed, holes filled (no fill colour shows through the drawing),
    small islands dropped (jacket stitches, rivets); islands above y=keep_small_above are kept (loose strands)."""
    m = nd.binary_closing(m, iterations=2)
    lab, n = nd.label(m)
    if n:
        sizes = nd.sum(m, lab, range(1, n + 1))
        cy = nd.center_of_mass(m, lab, range(1, n + 1))
        keep = [i + 1 for i in range(n) if sizes[i] >= 400 or
                (keep_small_above is not None and sizes[i] >= 25 and cy[i][0] < keep_small_above)]
        m = np.isin(lab, keep)
    m = nd.binary_fill_holes(m)
    return nd.gaussian_filter(m.astype(np.float32), 0.7)


def lin(y0, v0, y1, v1):
    return lambda y: v0 + (v1 - v0) * min(1.0, max(0.0, (y - y0) / (y1 - y0)))


def build(name, plate):
    """All the per-plate motion pieces. plate: uint8 (H, W, 3)."""
    H, W = plate.shape[:2]
    size = (W, H)
    light = L.light_map(plate)
    cfg = dict(light=light, flutters=[], fills=None, drips=None, ground=None, geo=None, mattes={}, keep=None)
    pf = plate.astype(np.float32)

    if name == "S1-01":
        her = L.poly_mask(size, [HER_01, HER_LEGS_01, UMBRELLA_01, SHAFT_01], 1.2)
        him = L.poly_mask(size, [HIM_01], 1.2)
        cfg["mattes"] = {"far": np.maximum(her, him), "mid": her}
        cfg["keep"] = face_keep(size, name, (245, 525, 52, 66), 14)               # his face
        # her hair: cut-out (warm or dark, never the blue denim or sky), roots pinned at the crown
        r, g, b = pf[..., 0], pf[..., 1], pf[..., 2]
        lum = 0.3 * r + 0.59 * g + 0.11 * b
        hair = (L.poly_mask(size, [HAIR_01]) > 0.5) & (((lum < 85) & (b < r + 10)) | (r - b > 70))
        hair = solid(hair, keep_small_above=590) * (b < r + 12)       # never the blue denim under the tips
        hair = nd.gaussian_filter(hair, 0.5)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        rr = np.hypot(xx - 660, (yy - 335) * 0.9)
        w_hair = L.smoothstep((rr - 110) / 210)
        f_hair = L.Flutter(hair, w_hair, amp=9.5, lift=-0.10, wave=(2.6, 240.0, 1.6), sway_y=0.12)
        # her skirt hem: pinned at the waist, only the lowest band moves, held still beside her legs
        skirt = (L.poly_mask(size, [SKIRT_01]) > 0.5) & (r - b > 25) & (lum > 60)
        skirt = solid(skirt)
        leg_guard = 1 - 0.85 * L.ellipse_mask(size, 632, 1372, 70, 40, 30)
        w_hem = L.smoothstep((yy - 1130) / 210) * leg_guard
        f_hem = L.Flutter(skirt, w_hem, amp=6.0, lift=0.0, wave=(2.2, 300.0, 1.0), sway_y=0.18)
        cfg["flutters"] = [f_hair, f_hem]
        fill_mask = nd.binary_dilation(np.maximum(hair, skirt) > 0.05, iterations=3).astype(np.float32)
        cfg["fills"] = L.fill_behind(pf, fill_mask)
        # wet road: rings everywhere wet, never on her, him, or the dry patch under her umbrella
        dry = L.ellipse_mask(size, 630, 1560, 175, 75, 25)
        gm = L.poly_mask(size, [GROUND_01], 2) * (1 - np.maximum(her, him)) * (1 - dry)
        cfg["ground"] = L.Ground(gm, size=lin(900, 9, 1672, 46), aspect=lin(900, 0.13, 1672, 0.22), rate=34,
                                 seed=101, splash_min=30)
        rim = [(330, 352), (393, 362), (436, 378), (483, 400), (795, 402), (872, 400), (937, 405)]
        per = [1.9, 2.3, 1.7, 2.1, 2.6, 1.8, 2.2]
        # phases: the drop at 436 lets go at 2.20 (shot 2 fully in 2.15: something moves at once)
        ph = [0.31, 1.07, 2.20 - 0.7 * 1.7, 0.66, 1.42, 0.12, 0.95]
        em = [(x, y, p, q, 6000.0, 3.0, 1480 - y - 60 * (k % 3), True)
              for k, ((x, y), p, q) in enumerate(zip(rim, per, ph))]
        cfg["drips"] = L.Drips(em, size, light, cfg["ground"])

    elif name in ("S1-03c", "S1-03d"):
        him = L.poly_mask(size, [HIM_03], 1.5)
        cfg["mattes"] = {"far": him, "mid": him}
        face = face_keep(size, name, FACE_03, 30)
        cfg["keep"] = face
        # soaked hair: only the outer tips stir (a smooth held warp of a thin band at the hair's edge)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r, g, b = pf[..., 0], pf[..., 1], pf[..., 2]
        lum = 0.3 * r + 0.59 * g + 0.11 * b
        head = nd.binary_dilation(L.poly_mask(size, [[p for p in HIM_03 if p[1] < 760] + [(380, 760), (0, 760)]])
                                  > 0.5, iterations=12)
        hair = nd.binary_closing(head & (lum < 75) & (face < 0.2), iterations=2)
        hair = nd.binary_opening(hair, iterations=1)
        d_out = nd.distance_transform_edt(~hair)                     # px outside the hair silhouette
        rr = np.hypot(xx - 300, (yy - 470) * 1.05)
        w = L.smoothstep((rr - 150) / 110) * np.clip(1 - d_out / 22.0, 0, 1) * (1 - face)
        w *= 1 - L.smoothstep((yy - 690) / 60)                     # shoulders and neck never move
        w = nd.gaussian_filter(w.astype(np.float32), 3)
        region = (nd.gaussian_filter(head.astype(np.float32), 0) * (w > 0.003)).astype(np.float32)
        f = L.Flutter(region, w, amp=3.4, lift=0.05, wave=(3.0, 300.0, 1.2), sway_y=0.1)
        cfg["flutters"] = [f]
        cfg["fills"] = pf
        gm = L.poly_mask(size, [LANE_03], 2) * (1 - him)
        cfg["ground"] = L.Ground(gm, size=lin(860, 8, 1672, 62), aspect=lin(860, 0.16, 1672, 0.24), rate=16,
                                 seed=303, splash_min=40)
        if name == "S1-03c":
            pts = [(24, 548), (82, 625), (116, 652), (140, 690), (165, 742), (516, 407), (401, 738)]
        else:
            pts = [(24, 545), (82, 622), (114, 650), (140, 684), (165, 738), (516, 405), (405, 714)]
        per = [2.1, 1.7, 2.5, 1.9, 2.3, 2.8, 2.4]
        # the chin drop lets go at 6.62 (shot 4 fully in 6.52); none falls during the c to d swap (8.62 to 8.78)
        ph = [0.40, 1.05, 0.20, 0.90, 1.55, 0.70, 6.62 - 0.7 * 2.4]
        falls = [330, 260, 230, 200, 150, 540, 230]
        em = [(x, y, p, q, 19000.0, 3.4, fl, False) for (x, y), p, q, fl in zip(pts, per, ph, falls)]
        cfg["drips"] = L.Drips(em, size, light)

    elif name == "S1-07t":
        him = L.poly_mask(size, [HIM_07T], 1.5)
        cfg["mattes"] = {}                       # top view: all rain is between the camera and the ground
        cfg["keep"] = np.zeros((H, W), np.float32)
        gm = L.poly_mask(size, [ROAD_07T], 2) * (1 - L.poly_mask(size, [HIM_07T], 3))
        g = L.Ground(gm, size=lin(300, 16, 1672, 38), aspect=lin(300, 0.36, 1672, 0.46), rate=46, seed=707,
                     splash_min=26)
        # ripples near him: a ring pair from each knee on the splash, then small rings off him
        for k, (x, y) in enumerate([(300, 1196), (430, 1180)]):
            g.add_burst(SPLASH + 0.02 * k, x, y, 85, 1.1, rings=3, alpha=0.75)
            g.add_burst(SPLASH + 0.35 + 0.05 * k, x, y, 60, 0.9, rings=2, alpha=0.5)
        for c in range(14):                       # drips off him into the water by his knees, every ~0.32 s
            x = 300 + 150 * L.hash01(77, c, 1)
            y = 1185 + 22 * L.hash01(77, c, 2)
            g.add_burst(SPLASH + 0.55 + 0.32 * c + 0.1 * L.hash01(77, c, 3), x, y, 22, 0.6, rings=1, alpha=0.55)
        cfg["ground"] = g
        cfg["geo"] = ("vp", 470.0, 2900.0, 0.42)   # rain falls away from the high camera toward the nadir
    return cfg


# ================================================================ v1 rollout (2026-11-16): every plate of version A
# Rain on every shot, the breeze VISIBLE in the surroundings (leaves, creepers, potted plants, flowering bushes, her
# skirt), wind toward picture LEFT. Plate px (941 x 1672). People mattes: work/seg/<plate>.png (seg_people.py).
SEG_DIR = __import__("pathlib").Path(__file__).resolve().parent / "work" / "seg"


def seg(name, size, below_water=None, plate=None):
    """People matte of a plate, cached per drawing (work/seg/<name>-<hash>.png): a swapped drawing (S1-08b to
    S1-08b3) gets its own matte automatically."""
    import hashlib
    from PIL import Image
    key = hashlib.md5(plate.tobytes()).hexdigest()[:10] if plate is not None else None
    path = SEG_DIR / (f"{name}-{key}.png" if key else f"{name}.png")
    if not path.exists():
        import seg_people
        import onnxruntime as ort
        sess = ort.InferenceSession(seg_people.MODEL, providers=["CPUExecutionProvider"])
        SEG_DIR.mkdir(parents=True, exist_ok=True)
        seg_people.seg(sess, Image.fromarray(plate)).save(path)
    m = np.asarray(Image.open(path).convert("L").resize(size), np.float32) / 255.0
    if below_water is not None:              # a puddle reflection is not a person in front of the rain
        m[below_water:] = 0
    return m


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def leaf_colour(pf, loose=False):
    """Leaves (green to yellow-green, lit or dark) and flowers (pink, purple), never sky blue, wall cream, skin.
    loose: the soft-focus leaves behind a close-up (less saturated), used only inside tight ROIs."""
    r, g, b = pf[..., 0], pf[..., 1], pf[..., 2]
    mx, mn = pf.max(-1), pf.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1)
    if loose:
        green = (g > r * 0.86) & (g > b * 1.05) & (sat > 0.12) & (mx > 15)
    else:
        green = (g > r * 0.90) & (g > b * 1.0) & (sat > 0.18) & (mx > 18)
    flower = (r > g * 1.12) & (b > g * 1.0) & (sat > 0.18) & (mx > 40)
    lamp = nd.binary_dilation(mx > 215, iterations=6)       # lamp glass and its glow are never leaves
    return (green | flower) & ~lamp


def leaves_layer(pf, rois, person, excl=(), amp=5.0, edge=22.0, seed=1, loose=False):
    """One Leaves layer from leaf-coloured pixels inside the ROIs (x0, y0, x1, y1, gain), never on people or excl
    polygons. Clusters are made solid (no speckle), tiny islands dropped. Weight: edge leaves and small clusters 1,
    the inner mass pinned (0 deeper than `edge` px), times the ROI gain; extended a little outside the leaves so the
    uncovered side samples correctly."""
    H, W = pf.shape[:2]
    size = (W, H)
    roi = np.zeros((H, W), np.float32)
    for x0, y0, x1, y1, gain in rois:
        roi[int(y0):int(y1), int(x0):int(x1)] = np.maximum(roi[int(y0):int(y1), int(x0):int(x1)], gain)
    m = leaf_colour(pf, loose) & (roi > 0) & (person < 0.3)
    if excl:
        m &= L.poly_mask(size, excl) < 0.5
    m = nd.binary_opening(m, iterations=1)
    m = nd.binary_closing(m, iterations=2)
    lab, n = nd.label(m)
    if n:
        sizes = nd.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i in range(n) if sizes[i] >= 120])
    m = nd.binary_fill_holes(m) & (person < 0.5)
    d_in = nd.distance_transform_edt(m)
    w = np.clip(1 - d_in / edge, 0, 1) ** 0.8 * m
    _, (iy, ix) = nd.distance_transform_edt(~m, return_indices=True)
    w = w[iy, ix]                                         # outside the leaves: the nearest leaf's weight
    w = nd.gaussian_filter(w.astype(np.float32), 2.0) * nd.gaussian_filter(roi, 6)
    w *= nd.gaussian_filter((person < 0.3).astype(np.float32), 2)   # never drag a person
    alpha = nd.gaussian_filter(m.astype(np.float32), 0.6)
    fill = L.fill_behind(pf, nd.binary_dilation(m, iterations=1).astype(np.float32))
    return L.Leaves(alpha, w, amp, seed=seed), fill, m


def blue_matte(pf, polys, size):
    """Umbrella cloth or the denim jacket inside polygons (both blue against warm light): hides the far/mid rain."""
    r, g, b = pf[..., 0], pf[..., 1], pf[..., 2]
    m = (L.poly_mask(size, polys) > 0.5) & (b > r + 8)
    m = nd.binary_fill_holes(nd.binary_closing(m, iterations=3))
    return nd.gaussian_filter(m.astype(np.float32), 1.2)


# (x0, y0, x1, y1, gain) leaf ROIs, ground polygon + ring size/aspect lines + rate, face boxes, drips, extras.
# Ring size and aspect: (y0, value0, y1, value1) linear in y (perspective).
V1 = {
    "S1-00w": dict(
        leaves=[(0, 0, 600, 360, 1.0), (500, 170, 941, 600, 0.9), (0, 540, 420, 960, 0.8), (430, 760, 560, 1010, 0.7)],
        ground=[(0, 990), (250, 930), (420, 880), (520, 875), (700, 900), (941, 980), (941, 1672), (0, 1672)],
        ring=((870, 3, 1672, 40), (870, 0.10, 1672, 0.22), 40), faces=[]),
    "S1-02a": dict(
        leaves=[(0, 0, 360, 120, 1.0), (0, 340, 140, 640, 1.0), (720, 640, 941, 1000, 0.9),
                (480, 300, 660, 560, 0.9)], loose=True, amp=1.7,
        blue=[rect(380, 0, 941, 520), rect(730, 940, 941, 1672)],
        faces=[(250, 420, 480, 525), (330, 520, 440, 625)], face_ell=(360, 520, 150, 175),
        drips=[((563, 407), 2.2, 4.20), ((682, 467), 1.9, 4.95), ((893, 510), 2.5, 5.60)], drip_fall=1250),
    "S1-03ha": dict(
        leaves=[(560, 150, 941, 640, 1.0), (330, 150, 560, 560, 0.6)],
        ground=[(0, 640), (300, 600), (941, 560), (941, 1672), (0, 1672)],
        ring=((560, 6, 1672, 52), (560, 0.12, 1672, 0.24), 30), faces=[],
        skirt=dict(poly=[(300, 420), (650, 420), (720, 640), (790, 780), (850, 860), (800, 930), (700, 990),
                         (560, 1022), (400, 1018), (300, 990), (290, 900), (300, 700)],
                   pin_y=(620, 330), amp=6.0),
        drips=[((100, 1180), 1.6, 9.90), ((198, 1250), 2.1, 10.45)], drip_fall=420, drip_land=True),
    "S1-04sa": dict(
        leaves=[(0, 0, 520, 90, 1.0), (0, 360, 120, 660, 1.0), (760, 560, 941, 920, 0.9),
                (540, 330, 680, 560, 0.9)], loose=True, amp=1.4,
        blue=[rect(400, 0, 941, 520), rect(760, 900, 941, 1672)],
        faces=[(220, 550, 470, 650), (320, 650, 440, 760)], face_ell=(350, 640, 150, 185),
        drips=[((562, 397), 2.1, 11.40), ((733, 462), 1.8, 11.75), ((893, 510), 2.4, 12.30)], drip_fall=1250),
    "S1-04ea": dict(leaves=[], faces=[(0, 680, 941, 1010), (330, 1000, 620, 1350)], near_only=True,
                    drips=[((422, 372), 2.3, 13.30), ((171, 546), 2.7, 14.10), ((523, 588), 2.0, 13.70),
                           ((276, 628), 2.5, 15.20), ((721, 541), 2.9, 14.60)], drip_fall=55, drip_max_y=665),
    "S1-05ta": dict(
        leaves=[(0, 0, 560, 760, 1.0), (560, 0, 941, 330, 1.0), (330, 380, 800, 640, 0.9)],
        excl=[[(430, 790), (460, 720), (640, 545), (700, 580), (520, 800)]],          # moss at the wall base
        ground=[(0, 1300), (120, 1180), (260, 980), (430, 770), (620, 560), (800, 360), (941, 230), (941, 1672),
                (0, 1672)],
        ground_out=[[(560, 870), (700, 830), (870, 900), (880, 1100), (790, 1180), (780, 1260), (640, 1260),
                     (560, 1130)]],
        ring=((230, 4, 1672, 34), (230, 0.20, 1672, 0.36), 34),
        blue=[[(560, 870), (700, 830), (870, 900), (880, 1100), (760, 1170), (600, 1140)]],
        faces=[(270, 720, 350, 800)]),
    "S1-05ja": dict(leaves=[], ground=rect(0, 230, 941, 1672), water=230,
                    ring=((230, 10, 1672, 66), (230, 0.28, 1672, 0.42), 34), faces=[(450, 1060, 600, 1190)]),
    "S1-05pb": dict(
        leaves=[(110, 0, 941, 200, 1.0), (150, 150, 560, 640, 0.9), (640, 160, 941, 520, 0.9),
                (420, 600, 941, 800, 0.8)],
        ground=[(0, 760), (300, 700), (560, 640), (941, 700), (941, 1672), (0, 1672)],
        ring=((640, 4, 1672, 50), (640, 0.12, 1672, 0.24), 34), faces=[],
        drips=[((300, 1212), 1.3, 20.48), ((334, 1208), 1.9, 21.05)], drip_fall=380, drip_land=True),
    "S1-06a": dict(
        leaves=[(0, 0, 520, 80, 1.0), (450, 0, 941, 560, 1.0), (560, 520, 820, 780, 0.9)],
        ground=[(830, 760), (941, 700), (941, 1672), (860, 1672)],
        ring=((700, 5, 1672, 30), (700, 0.14, 1672, 0.24), 8),
        faces=[(270, 330, 450, 430), (320, 420, 420, 500)], face_ell=(360, 410, 110, 130)),
    "S1-07a": dict(
        leaves=[(0, 0, 941, 140, 1.0), (0, 130, 300, 560, 1.0), (370, 140, 580, 360, 1.0),
                (400, 560, 800, 720, 0.9), (780, 120, 941, 600, 0.8)],
        ground=[(0, 1090), (300, 1010), (700, 790), (941, 650), (941, 1672), (0, 1672)],
        ring=((650, 4, 1672, 40), (650, 0.14, 1672, 0.26), 34), faces=[(280, 320, 410, 430)]),
    "S1-08ga": dict(leaves=[],
                    ground=[(620, 0), (941, 0), (941, 1672), (0, 1672), (0, 1560), (600, 1560)],
                    ring=((0, 10, 1672, 54), (0, 0.16, 1672, 0.26), 20), faces=[], near_gain=2.8),
    "S1-08b3": dict(
        leaves=[(160, 80, 420, 340, 0.9), (600, 180, 941, 640, 1.0), (180, 0, 280, 130, 0.8)],
        ground=[(290, 880), (560, 800), (941, 640), (941, 1672), (290, 1672)],
        ring=((640, 5, 1672, 40), (640, 0.14, 1672, 0.24), 22), faces=[(160, 540, 420, 780)]),
}
# pairs and triples share their geometry (same set, same camera); where they differ the entries below override
V1["S1-04sb"] = dict(V1["S1-04sa"], faces=[(220, 540, 470, 640), (320, 640, 440, 750)])
V1["S1-04en"] = V1["S1-04ea"]
V1["S1-05jb"] = dict(V1["S1-05ja"], ground=rect(0, 120, 941, 1672), water=120)
V1["S1-05pc"] = dict(V1["S1-05pb"], drips=[((300, 1212), 1.3, 21.30)])
V1["S1-06b"] = dict(V1["S1-06a"])
V1["S1-07b"] = dict(V1["S1-07a"], faces=[(270, 330, 400, 440)])
V1["S1-07c"] = dict(V1["S1-07a"], faces=[(220, 380, 340, 480)])
V1["S1-08gb"] = V1["S1-08ga"]
V1["S1-08c3"] = dict(V1["S1-08b3"], leaves=[(100, 0, 360, 300, 0.9), (640, 80, 941, 560, 1.0)],
                    faces=[(170, 590, 390, 780)])
# foliage on the pilot plates (added on top of their pilot settings)
V1_PILOT_LEAVES = {
    "S1-01": [(0, 0, 360, 180, 1.0), (150, 100, 340, 480, 0.8), (0, 520, 120, 680, 1.0), (370, 680, 520, 840, 0.9)],
    "S1-03c": [(320, 0, 720, 80, 1.0), (690, 100, 941, 820, 1.0)],
    "S1-03d": [(320, 0, 720, 80, 1.0), (690, 100, 941, 820, 1.0)],
    "S1-07t": [(0, 0, 941, 260, 1.0), (0, 250, 340, 1100, 1.0), (220, 170, 470, 560, 1.0), (330, 380, 941, 720, 0.9)],
}
V1_PILOT_LOOSE = {"S1-03c": 1.4, "S1-03d": 1.4}     # close-up: soft background leaves, magnified travel
V1_PILOT_EXCL = {"S1-07t": [[(450, 740), (480, 680), (650, 540), (700, 570), (520, 750)], rect(260, 650, 330, 770)]}
LEAF_AMP = 5.5          # edge-leaf travel at full gust, plate px (about 6 to 9 px on the 1080 frame)


def build_v1(name, plate):
    """v1 settings for any plate: the pilot's own settings (S1-01, S1-03c/d, S1-07t) plus foliage, or the generic
    spec above. Returns the same cfg shape as build() plus cfg['leaves'] (list of (Leaves, fill))."""
    H, W = plate.shape[:2]
    size = (W, H)
    pf = plate.astype(np.float32)
    if name in V1_PILOT_LEAVES:
        cfg = build(name, plate)
        person = seg(name, size, plate=plate)
        k = V1_PILOT_LOOSE.get(name)
        lv, fill, _ = leaves_layer(pf, V1_PILOT_LEAVES[name], person, excl=V1_PILOT_EXCL.get(name, ()),
                                   amp=LEAF_AMP * (k or 1.0), seed=sum(map(ord, name)), loose=bool(k))
        cfg["leaves"] = [(lv, fill)]
        cfg["leaf_mask"] = lv.alpha
        cfg["person"] = person
        return cfg
    sp = V1[name]
    light = L.light_map(plate)
    cfg = dict(light=light, flutters=[], fills=None, drips=None, ground=None, geo=None, mattes={}, keep=None,
               leaves=[], near_gain=1.0)
    person = seg(name, size, below_water=sp.get("water"), plate=plate)
    occl = person.copy()
    if sp.get("blue"):
        occl = np.maximum(occl, blue_matte(pf, sp["blue"], size))
    cfg["mattes"] = {"far": occl, "mid": occl}
    keep = np.zeros((H, W), np.float32)
    if sp.get("faces"):
        grown = [rect(x0 - 30, y0 - 30, x1 + 30, y1 + 30) for x0, y0, x1, y1 in sp["faces"]]
        keep = np.clip(L.poly_mask(size, grown, 10) * 1.6, 0, 1)
        if sp.get("face_ell"):
            keep = np.maximum(keep, L.ellipse_mask(size, *sp["face_ell"], 24))
    cfg["keep"] = keep
    cfg["face_boxes"] = sp.get("faces", [])
    cfg["person"] = person
    if sp.get("near_only"):
        cfg["near_gain"] = 2.4          # an extreme close-up: only the big soft drops right in front of the lens
    if sp.get("near_gain"):
        cfg["near_gain"] = sp["near_gain"]   # he fills the frame: more near drops so the rain still reads
    if sp.get("leaves"):
        lv, fill, _ = leaves_layer(pf, sp["leaves"], person, excl=sp.get("excl", ()),
                                   amp=LEAF_AMP * sp.get("amp", 1.0), seed=sum(map(ord, name)),
                                   loose=sp.get("loose", False))
        cfg["leaves"] = [(lv, fill)]
        cfg["leaf_mask"] = lv.alpha
    if sp.get("ground"):
        polys = sp["ground"] if isinstance(sp["ground"][0][0], (list, tuple)) else [sp["ground"]]
        gm = L.poly_mask(size, polys, 2) * (1 - np.clip(person * 1.5, 0, 1))
        if sp.get("ground_out"):
            gm *= 1 - L.poly_mask(size, sp["ground_out"], 4)
        (sz, asp, rate) = sp["ring"]
        cfg["ground"] = L.Ground(gm, size=lin(*sz), aspect=lin(*asp), rate=rate, seed=sum(map(ord, name)) * 7,
                                 splash_min=28)
    if sp.get("skirt"):
        k = sp["skirt"]
        r, b = pf[..., 0], pf[..., 2]
        sk = (L.poly_mask(size, [k["poly"]]) > 0.5) & (r > b + 15) & (person > 0.4)
        sk = solid(sk)
        yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
        w = L.smoothstep((yy - k["pin_y"][0]) / k["pin_y"][1])
        f = L.Flutter(sk, w, amp=k["amp"], lift=0.0, wave=(2.2, 300.0, 1.0), sway_y=0.12)
        cfg["flutters"] = [f]
        cfg["fills"] = L.fill_behind(pf, nd.binary_dilation(sk > 0.05, iterations=2).astype(np.float32))
    if sp.get("drips"):
        fall = sp.get("drip_fall", 300)
        em = []
        for (x, y), per, t_let in sp["drips"]:
            ph = t_let - 0.7 * per                 # the drop lets go at t_let
            fl = min(fall, sp.get("drip_max_y", 10 ** 6) - y)
            em.append((x, y, per, ph, 9000.0 if fall > 200 else 2500.0, 3.2, fl, bool(sp.get("drip_land"))))
        cfg["drips"] = L.Drips(em, size, light, cfg["ground"] if sp.get("drip_land") else None)
    return cfg
