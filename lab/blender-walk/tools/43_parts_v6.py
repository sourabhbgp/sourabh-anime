"""side_v6 step 2 (from 33_parts_v5.py, out: parts6/): as v5, plus the ARMS are rigid pieces too: upper arm, forearm
and hand, cut square to the bone at the elbow and the wrist, each lower piece carrying a hidden cap disc (the
arm's own pixels, outlined) so a bent joint shows a round elbow or wrist, never a seam or a step. Then run
42_hands_v6.py (curled fingers on the hand pieces).

v5 notes (from 22_parts_v3.py): as v3, plus the ANKLE is a rigid hinge too: each shin piece
is cut again just above the ankle pivot into shin (front) and foot (behind, foot + strap), with a hidden ankle cap
(disc around the ankle pivot, outlined front and back) on the foot piece. Pivots and cloth limits are unchanged.

v3 notes:

v3 change only: legs. v2 skinned each leg across the knee (LBS band), so it bent like rubber. Now:
- thigh piece = leg pixels above a flat cut through the knee pivot, square to the thigh axis (in FRONT)
- shin piece  = the rest of the leg (shin + foot + strap) (BEHIND), plus a hidden knee cap: a skin disc around the
  knee pivot on the thigh side of the cut, radius = the pivot's distance to the leg's FRONT edge, outlined on its
  front arc. At rest the thigh covers it; when the knee bends, it fills the front of the knee with a round,
  outlined knee (no gap, no corner).
Everything else (cloth, limits, pivots) is identical to v2, so parts2/plan.json is reused.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/43_parts_v6.py && ~/Desktop/blender-experiments/.venv/bin/python tools/42_hands_v6.py   (from lab/blender-walk/)

Changes vs 02_parts.py (side_v1):
- Sleeves are their own parts (near_sleeve, far_sleeve), each in FRONT of its arm. See-through's arm starts at the
  cuff, so the upper arm under the sleeve is synthesised: the arm's top rows smeared up the upper-arm axis.
- Flip-flop soles are their own parts (near_sole, far_sole), behind the foot. The strap stays on the foot.
  Holes left under the strap are filled with the sole's own top-surface colour.
- Leg tops are cut 35 px above the shorts hem (less hidden thigh = less to poke out of a swinging tube) and the
  baked hem outline (dotted seam on the leg) is inpainted away.
- Cloth limits: for each tube/sleeve, the relative rotation (limb minus cloth, deg, about the shared pivot) for
  which every limb pixel above the cloth hem stays hidden inside the cloth. The planner clamps to this range
  (the limb pushes the cloth; the cloth never lets the limb poke through).
"""
import json, os, math
import numpy as np, cv2
from PIL import Image

W, H = 1024, 1536
OUT = "parts6"
os.makedirs(OUT, exist_ok=True)
os.makedirs("check/v6", exist_ok=True)
src = np.array(Image.open("src/hero_side.png").convert("RGB")).astype(np.float32) / 255.0
yy, xx = np.mgrid[0:H, 0:W]


def st(name):
    im = Image.open(f"st/hero_side/{name}.png").convert("RGBA").resize((1536, 1536), Image.LANCZOS).crop((256, 0, 1280, 1536))
    return np.array(im).astype(np.float32) / 255.0


def comp(rgba, keep):
    a = (rgba[..., 3] > 0.02).astype(np.uint8)
    k, lab, stt, cen = cv2.connectedComponentsWithStats(a)
    m = np.zeros(a.shape, bool)
    for i in range(1, k):
        if stt[i][4] > 50 and keep(*cen[i]):
            m |= lab == i
    out = rgba.copy(); out[~m] = 0
    return out


def over(top, bot):
    a = top[..., 3:4]
    rgb = top[..., :3] * a + bot[..., :3] * bot[..., 3:4] * (1 - a)
    al = a + bot[..., 3:4] * (1 - a)
    return np.concatenate([np.where(al > 0, rgb / np.maximum(al, 1e-6), 0), al], -1)


def poly_mask(pts):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    return m.astype(bool)


def fill_holes(m):
    """Binary mask with its enclosed holes filled (flood the outside from a corner)."""
    m8 = m.astype(np.uint8) * 255
    ff = m8.copy()
    mask = np.zeros((H + 2, W + 2), np.uint8)
    cv2.floodFill(ff, mask, (0, 0), 255)
    return m | (ff == 0)


orig_a = np.clip((1.0 - src.min(-1)) / 0.22, 0, 1)

hair = over(st("front hair"), st("back hair"))
head = st("head")
neck = st("neck")
torso = st("topwear")
shorts = st("bottomwear")
hand = st("handwear")
legs = st("legwear")
feet = st("footwear")

PIV = {"near_shoulder": (485, 405), "far_shoulder": (437, 405), "near_elbow": (575, 680), "far_elbow": (352, 685),
       "hip": (468, 850), "far_hip": (468, 822)}


# ---- arms: hand layer + synthesised upper arm under the sleeve ----
def extend_up(rgba, sh, el, y_stop):
    """Smear the limb's top rows up the shoulder->elbow axis to y_stop (hidden under the sleeve)."""
    a = rgba[..., 3] > 0.5
    rows = np.nonzero(a.any(1))[0]
    y0 = rows.min()
    # first row whose width is >= 85 % of the width 25 rows lower: a full cross-section
    def width(y):
        xs = np.nonzero(a[y])[0]
        return xs.max() - xs.min() if len(xs) else 0
    yt = y0
    while width(yt) < 0.85 * width(yt + 25):
        yt += 1
    yt += 2
    slope = (el[0] - sh[0]) / (el[1] - sh[1])  # dx per dy along the arm
    tmpl = rgba[yt].copy()
    out = rgba.copy()
    for y in range(yt - 1, y_stop - 1, -1):
        off = int(round((y - yt) * slope))
        row = np.roll(tmpl, off, axis=0)
        keep = out[y, :, 3] < 0.99
        out[y, keep] = row[keep]
    return out, yt


near_hand = comp(hand, lambda x, y: x > 450)
far_hand = comp(hand, lambda x, y: x < 450)
near_hand, nyt = extend_up(near_hand, PIV["near_shoulder"], PIV["near_elbow"], 400)
far_hand, fyt = extend_up(far_hand, PIV["far_shoulder"], PIV["far_elbow"], 400)
JP = {"near": {"shoulder": (485, 405), "elbow": (575, 680), "wrist": (650, 815)},
      "far": {"shoulder": (437, 405), "elbow": (352, 685), "wrist": (330, 800)}}


def split_joint(rgba, P, top, label):
    """Upper piece = pixels above a cut square to the top->P axis through P (+3 px overlap, alpha-only cut);
    lower piece = the rest + a cap disc around P (clipped to the drawn arm, outlined on its arc)."""
    P = np.array(P, float); u = P - np.array(top, float); u /= np.linalg.norm(u); nv = np.array([-u[1], u[0]])
    a = rgba[..., 3] > 0.5
    tt = (xx - P[0]) * u[0] + (yy - P[1]) * u[1]
    above = tt <= 0
    up = rgba.copy(); up[~(tt <= 3), 3] = 0
    lo = rgba.copy(); lo[above, 3] = 0
    ds = []
    for sg in (1, -1):
        d = 0
        while a[int(round(P[1] + sg * nv[1] * d)), int(round(P[0] + sg * nv[0] * d))]:
            d += 1
        ds.append(d - 1)
    R = float(min(ds))
    rr = np.hypot(xx - P[0], yy - P[1])
    cap = (rr <= R + 0.5) & above & a
    lo[cap, :3] = rgba[cap, :3]; lo[cap, 3] = 1.0
    lo[cap & (rr >= R - 2.5), :3] = np.array([0.16, 0.10, 0.08], np.float32)
    print(label, "cap radius", R)
    return up, lo


ARM = {}
for sd, arr in (("near", near_hand), ("far", far_hand)):
    j = JP[sd]
    upper, rest = split_joint(arr, j["elbow"], j["shoulder"], sd + " elbow")
    fore, hand_p = split_joint(rest, j["wrist"], j["elbow"], sd + " wrist")
    ARM[sd] = (upper, fore, hand_p)
print("arm top rows (synth above):", nyt, fyt)

# ---- sleeves (as 02_parts) ----
NEAR_SLEEVE = [(398, 470), (400, 420), (418, 365), (460, 338), (508, 346), (538, 372), (555, 420), (563, 480),
               (566, 530), (530, 540), (500, 550), (470, 559), (446, 561), (436, 552), (434, 530), (418, 512), (405, 495)]
FAR_SLEEVE = [(395, 405), (372, 450), (356, 498), (350, 518), (366, 534), (404, 547), (430, 545), (430, 405)]
ns_m = poly_mask(NEAR_SLEEVE)
fs_m = poly_mask(FAR_SLEEVE)
near_sleeve = np.zeros((H, W, 4), np.float32)
near_sleeve[..., :3] = src
near_sleeve[..., 3] = orig_a * ns_m
navy = np.median(src[ns_m & (src.max(-1) < 0.3)], 0)
far_sleeve = np.zeros((H, W, 4), np.float32)
far_sleeve[..., :3] = navy
FAR_SLEEVE_BODY = [(408, 355), (390, 405), (374, 450), (358, 498), (352, 516), (366, 534), (404, 547), (485, 545), (485, 355)]
fb_m = poly_mask(FAR_SLEEVE_BODY) & (torso[..., 3] > 0.5) | fs_m
far_sleeve[..., 3] = fb_m.astype(np.float32)
vis_fs = fs_m & ~(torso[..., 3] > 0.5) | (fs_m & (xx < 404))
far_sleeve[vis_fs, :3] = src[vis_fs]
far_sleeve[vis_fs, 3] = orig_a[vis_fs]
# outline the hidden body's back/top edge (it can peek out from behind the torso when the sleeve swings)
OUTLINE = np.array([0.10, 0.10, 0.16], np.float32)
edge = fb_m & ~cv2.erode(fb_m.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool) & ~vis_fs & (yy < 540)
far_sleeve[edge, :3] = OUTLINE
# the torso piece cut away for the far cuff becomes a static back filler on the chest, BEHIND the far sleeve:
# when the sleeve swings, the shirt's back shows there instead of a white wedge
notch = fs_m & (xx < 404) & (torso[..., 3] > 0.02)
notch = cv2.dilate(notch.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & (torso[..., 3] > 0.02)
back_fill = torso.copy(); back_fill[~notch] = 0
torso[fs_m & (xx < 404), 3] = 0

# ---- feet: sole split from the strap ----
def split_sole(fw):
    """Sole slab (rebuilt as a clean slab: per column, the colour profile of the most complete column, measured up
    from the bottom edge) + the strap (largest navy piece, stays on the foot)."""
    rgb, a = fw[..., :3], fw[..., 3]
    navyish = (rgb[..., 2] - rgb[..., 0] > 0.08) & (rgb.max(-1) < 0.55) & (a > 0.3)
    strap = cv2.dilate(navyish.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (a > 0.02)
    strap &= ~((rgb.min(-1) > 0.6) & ~navyish)
    k, lab, stt, _ = cv2.connectedComponentsWithStats(strap.astype(np.uint8))
    strap = lab == 1 + int(np.argmax(stt[1:, 4]))
    sole_m = (a > 0.3) & ~strap
    k, lab, stt, _ = cv2.connectedComponentsWithStats(sole_m.astype(np.uint8))
    slab = lab == 1 + int(np.argmax(stt[1:, 4]))
    cols = np.nonzero(slab.sum(0) > 3)[0]
    bot = {x: np.nonzero(slab[:, x])[0].max() for x in cols}
    # thickness = contiguous run up from the bottom
    thick = {}
    for x in cols:
        y = bot[x]
        while y > 0 and slab[y - 1, x]:
            y -= 1
        thick[x] = bot[x] - y + 1
    T = int(np.percentile(list(thick.values()), 85))
    ref = max((x for x in cols if abs(thick[x] - T) <= 1), key=lambda x: -abs(x - cols.mean()))
    ref = min((x for x in cols if abs(thick[x] - T) <= 1), key=lambda x: abs(x - (cols.min() + cols.max()) / 2))
    prof = fw[bot[ref] - T + 1:bot[ref] + 3, ref].copy()  # top rim .. bottom outline (+2 rows of AA)
    sole = np.zeros_like(fw)
    for x in cols:
        if thick[x] >= 0.85 * T:  # complete column (ends, caps): keep the drawing
            m = slab[:, x]
            sole[m, x] = fw[m, x]
            sole[m, x, 3] = 1.0
            y1 = bot[x] + 1
            sole[y1:y1 + 2, x] = fw[y1:y1 + 2, x]
        else:
            y0 = bot[x] - T + 1
            sole[y0:y0 + len(prof), x] = prof
    print("sole thickness", T, "ref column", ref)
    strap_rgba = fw.copy(); strap_rgba[~strap] = 0
    return sole, strap_rgba


near_fw = comp(feet, lambda x, y: x < 500)
far_fw = comp(feet, lambda x, y: x > 500)
near_sole, near_strap = split_sole(near_fw)
far_sole, far_strap = split_sole(far_fw)

LEG_TOP = 1003  # the hem is at 1037..1058: 35+ px of hidden thigh under the tube
near_legw = comp(legs, lambda x, y: x < 460); near_legw[:LEG_TOP] = 0
far_legw = comp(legs, lambda x, y: x > 460); far_legw[:LEG_TOP] = 0
near_leg = over(near_strap, near_legw)
far_leg = over(far_strap, far_legw)

KNEE = {"near": ((385, 1178), (468, 850), (330, 1395)), "far": ((544, 1180), (468, 822), (592, 1392))}  # knee, hip, ankle


def split_leg(leg, s):
    """Rigid thigh piece above a flat cut square to the thigh axis at the knee; shin piece below + hidden knee cap."""
    (kx, ky), hip, ank = KNEE[s]
    P0 = np.array([kx, ky], float)
    ut = P0 - np.array(hip, float); ut /= np.linalg.norm(ut)        # down the thigh
    nt = np.array([-ut[1], ut[0]])                                    # +n = back of the leg (both legs)
    a = leg[..., 3] > 0.5
    tt = (xx - P0[0]) * ut[0] + (yy - P0[1]) * ut[1]
    above = tt <= 0
    # alpha-only cuts: the colour stays under the transparent side, so texture filtering at the cut does not pull
    # in black (that drew a dark line across the knee); the thigh runs 3 px past the cut over identical shin pixels
    thigh = leg.copy(); thigh[~(tt <= 3), 3] = 0
    shin = leg.copy(); shin[above, 3] = 0
    d = 0  # front-edge distance from the pivot (along -n)
    while a[int(round(P0[1] - nt[1] * d)), int(round(P0[0] - nt[0] * d))]:
        d += 1
    R = d - 1.0
    rr = np.hypot(xx - P0[0], yy - P0[1])
    nn = (xx - P0[0]) * nt[0] + (yy - P0[1]) * nt[1]
    cap = (rr <= R + 0.5) & above
    # the cap carries the drawing's own knee pixels (same colours as the knee), filled where the leg is thin
    skin = np.median(leg[cap & a, :3], 0)
    line = np.array([0.16, 0.10, 0.08], np.float32)
    shin[cap, :3] = np.where(a[cap][:, None], leg[cap, :3], skin)
    shin[cap, 3] = 1.0
    arc = cap & (rr >= R - 2.5) & (nn < 0)                            # outline on the FRONT half of the arc
    shin[arc, :3] = line
    edge = (rr > R - 0.5) & (rr <= R + 0.5) & above
    shin[edge, 3] = 0.5
    print(s, "knee cap radius (front edge distance)", R, "skin", np.round(skin, 3))
    return thigh, shin


near_thigh, near_shin = split_leg(near_leg, "near")
far_thigh, far_shin = split_leg(far_leg, "far")

ANK = {"near": ((330, 1395), (385, 1178)), "far": ((592, 1392), (544, 1180))}  # ankle, knee


def split_ankle(shin_in, s, front_up=30.0, back_up=10.0):
    """Shin piece above a slanted cut (in FRONT, 3 px overlap), foot piece below (BEHIND) with a cap disc around the
    ankle pivot, clipped to the leg, outlined on its arc. The cut runs from the front ankle crease (front_up px above
    the pivot along the shin) to the back of the ankle (back_up px above), so both corners of the foot piece sit on
    the cap circle: when the foot turns, the cap fills the front and back of the ankle (no notch, no stray line)."""
    P0 = np.array(ANK[s][0], float)
    us = P0 - np.array(ANK[s][1], float); us /= np.linalg.norm(us)    # down the shin
    ns = np.array([-us[1], us[0]])                                    # +n = back
    a = shin_in[..., 3] > 0.5

    def edge(up, sgn):
        c = P0 - us * up; d = 0
        while a[int(round(c[1] + sgn * ns[1] * d)), int(round(c[0] + sgn * ns[0] * d))]:
            d += 1
        return c + sgn * ns * (d - 1)

    F, B = edge(front_up, -1), edge(back_up, 1)
    t = (B - F) / np.linalg.norm(B - F); nrm = np.array([-t[1], t[0]])
    if nrm @ (-us) < 0:
        nrm = -nrm                                                    # nrm points up the shin (toward the knee)
    dd = (xx - F[0]) * nrm[0] + (yy - F[1]) * nrm[1]                  # > 0 above the cut
    above = dd >= 0
    shin = shin_in.copy(); shin[~(dd >= -3), 3] = 0
    foot = shin_in.copy(); foot[above, 3] = 0
    R = float(max(np.linalg.norm(F - P0), np.linalg.norm(B - P0))) + 1
    rr = np.hypot(xx - P0[0], yy - P0[1])
    cap = (rr <= R + 0.5) & above & a                                 # clipped to the drawn leg: never seen at rest
    skin = np.median(shin_in[cap, :3], 0)
    line = np.array([0.16, 0.10, 0.08], np.float32)
    foot[cap, :3] = shin_in[cap, :3]
    foot[cap, 3] = 1.0
    arc = cap & (rr >= R - 2.5)
    foot[arc, :3] = line
    print(s, "ankle cut front", np.round(F - P0, 1), "back", np.round(B - P0, 1), "cap radius", round(R, 1))
    return shin, foot


near_shin, near_foot = split_ankle(near_shin, "near")
far_shin, far_foot = split_ankle(far_shin, "far")

# ---- shorts (as 02_parts) ----
seam = 485 + (yy - 900) * (15.0 / 150.0)
far_vis = (shorts[..., 3] > 0.3) & (yy > 880) & (xx > seam)
dark = np.median(src[far_vis & (src.max(-1) < 0.25)], 0)
near_tube = (shorts[..., 3] > 0.02) & (yy > 850) & (xx <= seam)
SH = 40
body = np.zeros((H, W, 4), np.float32)
nt_rgba = np.concatenate([src, shorts[..., 3:4]], -1) * near_tube[..., None]
body[:, SH:] = nt_rgba[:, :-SH]
grey = (body[..., :3].max(-1) - body[..., :3].min(-1) < 0.06) & (body[..., :3].mean(-1) > 0.28) & (body[..., 3] > 0.5)
grey = cv2.dilate(grey.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (body[..., 3] > 0.5)
body[grey, :3] = dark
far_tube = body
far_tube[far_vis] = shorts[far_vis]
far_tube[far_vis, :3] = src[far_vis]
top = (shorts[..., 3] > 0.5) & (yy > 850) & (yy <= 880) & (xx > seam - 60)
far_tube[top, :3] = dark; far_tube[top, 3] = 1.0
# v6: the far tube now follows its thigh closely, so its hidden body (a full copy of the near tube) swung far out
# behind as a skirt flap. Trim it to the far thigh plus a small margin, and outline the new back edge.
back_line = 432 + (yy - 850) * 0.2
keep = (xx >= back_line) | (yy < 870)
edge_m = keep & ~(cv2.erode(keep.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)) & (far_tube[..., 3] > 0.5) & (yy >= 870)
far_tube[~keep, 3] = 0
far_tube[edge_m, :3] = np.array([0.08, 0.08, 0.09], np.float32)
shorts_near = shorts.copy()
shorts_near[far_vis] = 0

ORDER = ["far_hand", "far_fore", "far_arm", "back_fill", "far_sleeve", "far_sole", "far_foot", "far_shin", "far_thigh", "far_tube", "near_sole", "near_foot", "near_shin", "near_thigh",
         "shorts_near",
         "neck", "torso", "head", "hair", "near_hand", "near_fore", "near_arm", "near_sleeve"]
P = dict(far_arm=ARM["far"][0], far_fore=ARM["far"][1], far_hand=ARM["far"][2], back_fill=back_fill, far_sleeve=far_sleeve, far_sole=far_sole, far_foot=far_foot, far_shin=far_shin, far_thigh=far_thigh, far_tube=far_tube,
         near_sole=near_sole, near_foot=near_foot, near_shin=near_shin, near_thigh=near_thigh, shorts_near=shorts_near, neck=neck, torso=torso, head=head,
         hair=hair, near_arm=ARM["near"][0], near_fore=ARM["near"][1], near_hand=ARM["near"][2], near_sleeve=near_sleeve)

covered = np.zeros((H, W), bool)
meta = {"order": ORDER, "parts": {}}
FULL = {}
for n in reversed(ORDER):
    p = P[n]
    a = p[..., 3].copy()
    solid = cv2.dilate((a > 0.5).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    a = np.where(solid, a, 0.0)
    a[a < 0.03] = 0
    own = (a > 0.5) & ~covered
    edge_px = own & (a < 0.999)
    rgb = p[..., :3].copy()
    rgb[own] = src[own]
    ae = np.maximum(a[edge_px], 0.05)[:, None]
    rgb[edge_px] = np.clip((src[edge_px] - (1 - ae)) / ae, 0, 1)
    covered |= a > 0.5
    out = np.concatenate([rgb, a[..., None]], -1)
    if n.endswith("_thigh") or n.endswith("_shin"):
        # the shorts hem outline baked into the leg's edge pixels (dotted seam): inpaint dark interior pixels
        # in the band around the hem, away from the leg's own silhouette outline
        inner = cv2.erode((a > 0.5).astype(np.uint8), np.ones((11, 11), np.uint8)).astype(bool)
        lum = rgb.mean(-1)
        band = (yy > LEG_TOP) & (yy < 1075) & inner & (lum < 0.42)
        band = cv2.dilate(band.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & inner
        img = (rgb * 255).astype(np.uint8)
        fixed = cv2.inpaint(img, band.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA)
        out[band, :3] = fixed[band] / 255.0
        print(n, "seam pixels inpainted:", int(band.sum()))
    FULL[n] = out
    ys, xs = np.nonzero(a > 0.004)
    x0, y0, x1, y1 = max(xs.min() - 4, 0), max(ys.min() - 4, 0), min(xs.max() + 5, W), min(ys.max() + 5, H)
    Image.fromarray((out[y0:y1, x0:x1] * 255).round().astype(np.uint8), "RGBA").save(f"{OUT}/{n}.png")
    meta["parts"][n] = {"bbox": [int(x0), int(y0), int(x1), int(y1)]}

meta["pivots"] = json.load(open("parts/parts.json"))["pivots"]
meta["floor"] = {"near": 1484, "far": 1456}
meta["height_px"] = 1475


# ---- cloth limits: allowed relative rotation (limb - cloth) so no limb pixel shows above the cloth hem ----
def rotate_mask(m, piv, deg):
    M = cv2.getRotationMatrix2D((float(piv[0]), float(piv[1])), deg, 1.0)  # +deg = CCW in the picture
    return cv2.warpAffine(m.astype(np.uint8), M, (W, H), flags=cv2.INTER_NEAREST) > 0


def limits(limb, cover, cloth, piv, margin=4, rng=25.0):
    cov = cv2.erode(cover.astype(np.uint8), np.ones((2 * margin + 1,) * 2, np.uint8)).astype(bool)
    cols = np.nonzero(cloth.any(0))[0]
    bottom = np.full(W, -1)
    for x in cols:
        bottom[x] = np.nonzero(cloth[:, x])[0].max()
    bottom[:cols.min()] = bottom[cols.min()]
    bottom[cols.max() + 1:] = bottom[cols.max()]
    above = yy < (bottom[None, :] - margin)
    ok = []
    for d in np.arange(-rng, rng + 0.01, 0.25):
        lm = rotate_mask(limb, piv, d)
        bad = int((lm & above & ~cov).sum())
        ok.append((d, bad))
    b0 = dict(ok)[0.0]
    good = [d for d, b in ok if b <= b0 + 25]  # nothing newly exposed vs rest (rest count = slanted-hem AA edge)
    # the contiguous range around 0
    lo = hi = 0.0
    while any(abs(g - (lo - 0.25)) < 1e-6 for g in good):
        lo -= 0.25
    while any(abs(g - (hi + 0.25)) < 1e-6 for g in good):
        hi += 0.25
    return [lo, hi], dict(ok)[0.0]


A = {n: FULL[n][..., 3] > 0.5 for n in FULL}
A["near_leg"] = A["near_thigh"] | A["near_shin"] | A["near_foot"]
A["far_leg"] = A["far_thigh"] | A["far_shin"] | A["far_foot"]
tube_near = A["shorts_near"] & (yy > 880) & (xx <= seam + 6)
lim = {}
lim["near_tube"], b0 = limits(A["near_leg"] & (yy < 1100), A["shorts_near"], tube_near, PIV["hip"])
lim["far_tube"], b1 = limits(A["far_leg"] & (yy < 1100), A["far_tube"], A["far_tube"], PIV["far_hip"])  # v6: the near tube moves now; only the far tube may hide the far thigh
lim["near_sleeve"], b2 = limits(A["near_arm"] & (yy < 600), A["near_sleeve"], A["near_sleeve"], PIV["near_shoulder"])
lim["far_sleeve"], b3 = limits(A["far_arm"] & (yy < 600), A["far_sleeve"] | A["torso"], A["far_sleeve"] & (xx < 440), PIV["far_shoulder"])
print("cloth limits (limb minus cloth, deg):", lim, "rest violations:", b0, b1, b2, b3)
meta["cloth_limits"] = lim
json.dump(meta, open(f"{OUT}/parts.json", "w"), indent=1)

canvas = np.ones((H, W, 3), np.float32)
for n in ORDER:
    x0, y0, x1, y1 = meta["parts"][n]["bbox"]
    p = np.array(Image.open(f"{OUT}/{n}.png")).astype(np.float32) / 255
    a = p[..., 3:4]
    canvas[y0:y1, x0:x1] = p[..., :3] * a + canvas[y0:y1, x0:x1] * (1 - a)
d = np.abs(canvas - src).max(-1) * 255
print("rest recomposite vs original: mean %.2f, max %.0f, px>24: %d" % (d.mean(), d.max(), (d > 24).sum()))
Image.fromarray((canvas * 255).round().astype(np.uint8)).save("check/v6/rest_recomposite.png")
Image.fromarray(np.clip(d * 4, 0, 255).astype(np.uint8)).save("check/v6/rest_diff.png")
# parts sheet on magenta
names = ["near_arm", "near_fore", "near_hand", "far_arm", "far_fore", "far_hand"]
ims = [Image.open(f"{OUT}/{n}.png") for n in names]
sheet = Image.new("RGBA", (sum(i.width for i in ims) + 10 * len(ims), max(i.height for i in ims)), (255, 0, 255, 255))
x = 0
for i in ims:
    sheet.alpha_composite(i, (x, 0)); x += i.width + 10
sheet.convert("RGB").save("check/v6/parts_sheet.png")
