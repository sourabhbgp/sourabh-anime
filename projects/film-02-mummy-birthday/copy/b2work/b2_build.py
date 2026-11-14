#!/usr/bin/env python3
"""b2 builder: derives screens/masks/spoon poses and writes panel-map.d/b2.json + b2work/patches.json.
Run with .venv-parler/bin/python from copy/."""
import json, math, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, 'b2work')
K = 1920 / 1672
OUT = {}
def fr(x, y): return [x * K, y * K]                      # art px -> frame px
def similarity(o1, o2, n1, n2):
    """old pts -> new pts: returns k, rot(deg), fn"""
    vo = (o2[0]-o1[0], o2[1]-o1[1]); vn = (n2[0]-n1[0], n2[1]-n1[1])
    k = math.hypot(*vn) / math.hypot(*vo); rho = math.atan2(vn[1], vn[0]) - math.atan2(vo[1], vo[0])
    c, s = math.cos(rho), math.sin(rho)
    def fn(p):
        dx, dy = p[0]-o1[0], p[1]-o1[1]
        return [n1[0] + k*(c*dx - s*dy), n1[1] + k*(s*dx + c*dy)]
    return k, math.degrees(rho), fn
def place_from(o1, o2, n1, n2):
    k = math.hypot(n2[0]-n1[0], n2[1]-n1[1]) / math.hypot(o2[0]-o1[0], o2[1]-o1[1])
    dx = ((n1[0]-k*o1[0]) + (n2[0]-k*o2[0])) / 2; dy = ((n1[1]-k*o1[1]) + (n2[1]-k*o2[1])) / 2
    return [round(k, 4), round(k, 4), round(dx, 1), round(dy, 1)]
def place_pt(k, old, new): return [round(k, 4), round(k, 4), round(new[0]-k*old[0], 1), round(new[1]-k*old[1], 1)]

# ---------- hook-c: grip (spoon fit), floor (spoon fit)
LO, BO = (405, 470), (770, 1180)                       # old grip spoon loop, bowl (stage px)
LN, BN = fr(1028, 239), fr(1262, 574)                  # new grip spoon (frame px)
kg, rho_g, Tg = similarity(LO, BO, LN, BN)
place_grip = place_from(LO, BO, LN, BN)
F_SPR = 1157 / 1157 * 1.039                            # new sprite is 1.039x shorter in axis units than the old one (handled per fit)
SP_L, SP_B = (99-578.5, 89-562), (916-578.5, 937-562)  # new sprite landmarks (mirrored, from centre)
SP_AX = math.hypot(SP_B[0]-SP_L[0], SP_B[1]-SP_L[1])
OLD_AX = math.hypot(854, 876)
rel = OLD_AX / SP_AX                                   # old sprite scale -> equivalent new sprite scale at same size
def U(p, a, s): return {"x": round(p[0], 2), "y": round(p[1], 2), "a": round(a, 2), "s": round(s, 4)}
D0p = Tg((663, 925.5)); D1p = Tg((600, 1900))
D0 = U(D0p, 21.5 + rho_g, .4875 * kg * rel); D1 = U(D1p, 6 + rho_g, .52 * kg * rel)
# floor
LFo, BFo = (167, 942), (542, 1200)
LFn, BFn = fr(775, 489), fr(1139, 654)
kf, rho_f, Tf = similarity(LFo, BFo, LFn, BFn)
place_floor = place_from(LFo, BFo, LFn, BFn)
def R(a, p):
    t = math.radians(a); return (p[0]*math.cos(t)-p[1]*math.sin(t), p[0]*math.sin(t)+p[1]*math.cos(t))
def tf(p, a, s1, s2, bb):
    q = R(bb, p); return R(a, (q[0]*s1, q[1]*s2))
# L: keep s2/s1 ratio and inner turn; solve outer turn a and s1 so loop->bowl maps to the new target (visual bowl; sprite bowl is ~5.7% further along)
vt = (BFn[0]-LFn[0], BFn[1]-LFn[1]); ext = 1.057; vt = (vt[0]*ext, vt[1]*ext)
best = None
for a10 in range(-900, 0, 1):
    a = a10/10
    for s1k in [x/1000 for x in range(300, 900, 4)]:
        s1, s2, bb = s1k, s1k*(.375/.635), 30.055
        A, Bq = tf(SP_L, a, s1, s2, bb), tf(SP_B, a, s1, s2, bb)
        v = (Bq[0]-A[0], Bq[1]-A[1]); e = math.hypot(v[0]-vt[0], v[1]-vt[1])
        if best is None or e < best[0]: best = (e, a, s1, s2, bb, A)
e, a, s1, s2, bb, A = best
L = {"x": round(LFn[0]-A[0], 2), "y": round(LFn[1]-A[1], 2), "a": round(a, 2), "s1": round(s1, 4), "s2": round(s2, 4), "b": bb}
print('L fit err', round(e, 2), L)
E0 = U((L["x"]-45, -240), 8 + rho_f, .634 * kf * rel); EM = {"a": 0, "s": round(.527 * kf * rel, 4)}
shadow_ang = 24
OUT['hook'] = dict(D0=D0, D1=D1, L=L, E0=E0, EM=EM)
panels = {}
panels_src = {}
def panel(old, new, place, measured=True):
    panels[old] = {"src": new, "place": place, "measured": measured}
V9 = 'assets/img/v9c/'; V8 = 'assets/img/v8/'; W = 'assets/new/w/'; D = 'assets/new/derived/'
panel(V9+'s5k-call.png', W+'s5k-call.png', None)
panel(V9+'s5k-hurt.png', W+'s5k-hurt.png', None)
panel(V9+'hk-grip.png', W+'hk-grip.png', place_grip)
panel(V9+'hk-open.png', W+'hk-open.png', place_grip)
panel(V9+'hk-open-hand.png', D+'hk-open-hand.png', place_grip)
panel(V9+'hk-floor-empty.png', W+'hk-floor-empty.png', place_floor)
panel(V9+'hk-floor.png', W+'hk-floor.png', place_floor)
# spill: scales about its own origin (545,1209) old -> centroid of the new puddle
spill_c = fr(1079, 730)
panel(V9+'hk-spill.png', D+'hk-spill.png', place_pt(kf, (545, 1209), spill_c))
panel(V9+'hk-still.png', W+'hk-still.png', None)
panels_src[V9+'hk-spoon.png'] = D+'hk-spoon.png'
json.dump(OUT, open('b2work/poses.json', 'w'), indent=1)

# ---------- b-s5 panels
for n, v in [('s5k-call', V8), ('s5k-spoon', V8), ('s5k-cover', V8), ('s5r-hand', V8), ('s5r-ots-b', V8), ('s5r-angry-b', V8), ('s5r-door', V8)]:
    pass
FACE = {}   # per-panel face anchors, art px (re-measure when the art is redrawn)
exec(open('b2work/anchors.py').read())
def pl(old_pts, new_pts): return place_from(old_pts[0], old_pts[1], new_pts[0], new_pts[1])
# panel places (two feature points each; the overlay places below are explicit)
panel(V8+'s5k-call.png', W+'s5k-call.png', pl(((556, 686), (616, 694)), (fr(*A['call_eyeL']), fr(*A['call_eyeR']))))
panel(V8+'s5k-spoon.png', W+'s5k-spoon.png', place_pt(.75, (480, 1000), fr(*A['spoon_mid'])))
panel(V8+'s5k-cover.png', W+'s5k-cover.png', place_pt(.8, (560, 1300), fr(*A['cover_pt'])))
panel(V8+'s5r-hand.png', W+'s5r-hand.png', place_pt(.9, (640, 1300), fr(*A['hand_pt'])))
panel(V8+'s5r-ots-b.png', W+'s5r-ots-b.png', place_pt(.7, (760, 980), fr(*A['ots_scr'])))
panel(V8+'s5r-angry-b.png', W+'s5r-angry-b.png', place_pt(.8, (760, 800), fr(*A['angry_eye'])))
panel(V8+'s5r-door.png', W+'s5r-door.png', place_pt(.75, (480, 520), fr(*A['door_face'])))

kb_hook = {
 'akb': {'origin': fr(*A['call_eyeR'])}, 'bkb': {'origin': fr(*A['call_eyeR'])},
 'ckb': {'origin': [round(v, 1) for v in Tg((560, 820))]}, 'dkb': {'origin': [round(v, 1) for v in Tg((560, 820))]},
 'ekb': {'origin': [round(v, 1) for v in Tf((420, 1100))]},
 'fkb': {'origin': fr(*A['still_back'])},
}
kb_bs5 = {
 'akb': {'origin': fr(*A['call_face'])}, 'ckb': {'origin': fr(*A['call_face'])},
 'bkb': {'origin': fr(*A['ots_scr'])}, 'ekb': {'origin': fr(*A['ots_scr'])},
 'dkb': {'origin': fr(*A['angry_eye'])}, 'fkb': {'origin': fr(*A['angry_eye'])},
 'gkb': {'origin': fr(*A['spoon_mid'])}, 'hkb': {'origin': fr(*A['hand_pt'])},
 'jkb': {'origin': fr(*A['cover_pt'])}, 'kkb': {'origin': fr(*A['door_face'])},
}
for d in (kb_hook, kb_bs5):
    for v in d.values(): v['origin'] = [round(x, 1) for x in v['origin']]

# ---------- screens
from screens import detect
HD = {'ots': (1440, 2552, -1.69, 0.0, .752351), 'angry': (1440, 2552, -1.69, 0.0, .752351), 'hand': (1440, 2557, -.63, 0.0, .75088), 'door': (1440, 2601, 0.0, -15.38, .75)}
SC = {'ots': ('s5r-ots-b', A['seed_ots'], 1.0), 'angry': ('s5r-angry-b', A['seed_angry'], 2.2), 'hand': ('s5r-hand', A['seed_hand'], 1.0), 'door': ('s5r-door', A['seed_door'], 1.0)}
def homography(src, dst):
    M = []; b = []
    for (x, y), (u, v) in zip(src, dst):
        M.append([x, y, 1, 0, 0, 0, -u*x, -u*y]); b.append(u)
        M.append([0, 0, 0, x, y, 1, -v*x, -v*y]); b.append(v)
    h = np.linalg.solve(np.array(M, float), np.array(b, float)); return np.append(h, 1).reshape(3, 3)
def matrix3d(H):
    a, b, c = H[0]; d, e, f = H[1]; g, h, i = H[2]
    v = [a, d, 0, g, b, e, 0, h, 0, 0, 1, 0, c, f, 0, i]
    return 'matrix3d(' + ','.join(repr(float(x)) for x in v) + ')'
overlay = {}; patches = []
OLDM = {'ots': 'matrix3d(0.30183545,-0.078339542,0,-7.0967768e-05,-0.011249747,0.43225056,0,-1.7853527e-06,0,0,1,0,712,1018,0,1)',
        'angry': 'matrix3d(0.096300343,-0.087864167,0,-7.8096396e-05,-0.023157893,0.31721053,0,-1.3157894e-05,0,0,1,0,1386,950,0,1)',
        'hand': 'matrix3d(0.30534741,-0.097878084,0,-0.00014390421,-0.071202532,0.8298365,0,-3.9556963e-05,0,0,1,0,897,172,0,1)',
        'door': 'matrix3d(0.15663526,-0.027260399,0,-1.9374334e-05,0.007672414,0.16511494,0,5.7471265e-06,0,0,1,0,1043,1282,0,1)'}
for key, (nm, seed, ext) in SC.items():
    blob, q, area = detect(nm, seed)
    if key == 'door': q = [[1177,511],[1430,548],[1425,648],[1169,618]]   # laptop corners; the right half is hidden behind his head
    q = [fr(*p) for p in q]                          # TL,TR,BR,BL frame px
    if ext != 1.0:
        q = [q[0], [q[0][0]+(q[1][0]-q[0][0])*ext, q[0][1]+(q[1][1]-q[0][1])*ext],
             [q[3][0]+(q[2][0]-q[3][0])*ext, q[3][1]+(q[2][1]-q[3][1])*ext], q[3]]
    w, h, tx, ty, ws = HD[key]
    sx = (1920/1440)/ws; sy = (1080/h)/ws
    place = [round(sx, 5), round(sy, 5), round(-sx*tx, 3), round(-sy*ty, 3)]
    box = [[x*1440/1920, y*h/1080] for x, y in q]
    H = homography([(0, 0), (1600, 0), (1600, 1200), (0, 1200)], box)
    m = matrix3d(H)
    patches.append([OLDM[key], m])
    # mask: the visible blue blob, grown 2 px, at frame size
    mk = ndi.binary_dilation(blob, iterations=2)
    img = Image.fromarray((ndi.gaussian_filter(mk.astype(float), .7)*255).astype(np.uint8)).resize((1920, 1080), Image.LANCZOS)
    rgba = Image.new('RGBA', (1920, 1080), (255, 255, 255, 0)); rgba.putalpha(img)
    rgba.save(f'new/derived/s5r-{ {"ots":"ots","angry":"angry","hand":"hand","door":"door"}[key]}-scr.png')
    overlay[key] = place
    print(key, 'quad', [[round(v) for v in p] for p in q], 'place', place)
SCP = {'ots': ('bkb.o1', 'ekb.o1'), 'angry': ('dkb.o1', 'fkb.o1'), 'hand': ('hkb.o1',), 'door': ('kkb.o1',)}
ov_bs5 = {}
for key, names in SCP.items():
    for n in names: ov_bs5[n] = {'place': overlay[key]}
src = dict(panels_src)
src[V9+'b-frame0-comp.png'] = D+'b-frame0-comp.png'; src[V9+'b-frame0.png'] = D+'b-frame0-comp.png'
for k, nm in [('ots', 's5r-ots'), ('angry', 's5r-angry'), ('hand', 's5r-hand'), ('door', 's5r-door')]:
    src[V8+nm+'-scr.png'] = D+nm+'-scr.png'
for nm in ['s5k-call', 's5r-angry', 's5r-door']:
    for k in range(4): src[f'assets/img/mouths/{nm}/mouth{k}.png'] = f'assets/new/mouths/{nm}/mouth{k}.png'

# glows (stage fills, old centre -> new screen centre)
fills = {
 'bgl': place_pt(1.0, (380, 1000), fr(*A['ots_scr'])), 'egl': place_pt(1.0, (380, 1000), fr(*A['ots_scr'])),
 'dgl': place_pt(.8, (1080, 860), fr(*A['angry_glow'])), 'fgl': place_pt(.8, (1080, 860), fr(*A['angry_glow'])),
 'hgl': place_pt(1.3, (640, 1300), fr(*A['hand_glow'])), 'kgl': place_pt(.5, (760, 1060), fr(*A['door_glow'])),
}
# hook overlays
ov_hook = {
 'csteam': {'place': place_pt(kg, (860, 1130), fr(*A['pot_c']))}, 'dsteam': {'place': place_pt(kg, (860, 1130), fr(*A['pot_c']))},
 'shadow': {'place': place_pt(1.0, (430, 1107), [(LFn[0]+BFn[0])/2, (LFn[1]+BFn[1])/2])},
 'scanbox': {'place': [1.77778, 0.5625, 0, 0]},
 'mark': {'place': [0.5625, 0.5625, 20.6, -87.4]},   # rewind icon, old (70,262) -> frame (60,60) top-left
}
for r in ['dsp', 'dg1', 'dg2', 'esp', 'eg1', 'eg2']: ov_hook[r] = {'place': [1, 1, 0, 0]}
for r in ['am']: ov_hook[r] = {'place': A['call_mouth_place']}
ov_bs5['am'] = {'place': A['call_mouth_place']}; ov_bs5['cm'] = {'place': A['call_mouth_place']}
ov_bs5['dm'] = {'place': A['angry_mouth_place']}; ov_bs5['fm'] = {'place': A['angry_mouth_place']}
ov_bs5['km'] = {'place': A['door_mouth_place']}
M = {"panels": panels, "src": src, "scenes": {
  "hook-c": {"kb": kb_hook, "overlays": ov_hook},
  "b-s5": {"kb": kb_bs5, "overlays": ov_bs5, "fills": {k: {"place": v} for k, v in fills.items()}}}}
json.dump(M, open('panel-map.d/b2.json', 'w'), indent=1)
# patches (literal strings in video/wide/<sid>.html)
h = OUT['hook']
def u(n, p): return f'U({p["x"]}, {p["y"]}, {p["a"]}, {p["s"]})'
HP = [
 ('const D0 = U(663, 925.5, 21.5, 0.4875), D1 = U(600, 1900, 6, 0.52);', f'const D0 = {u("D0", h["D0"])}, D1 = {u("D1", h["D1"])};'),
 ('const E0 = U(300, -180, 8, 0.634), EM = { a: 0, s: 0.527 };', f'const E0 = {u("E0", h["E0"])}, EM = {{ a: 0, s: {h["EM"]["s"]} }};'),
 ('const L = { x: 390.806, y: 1088.705, a: -33.323, s1: 0.635, s2: 0.375, b: 30.055 };', 'const L = ' + json.dumps(h["L"]).replace('"', '') + ';'),
 ('rotation: 30 }', f'rotation: {shadow_ang} }}'), ('rotate(30deg)', f'rotate({shadow_ang}deg)'),
]
json.dump({"hook-c": HP, "b-s5": patches}, open('b2work/patches.json', 'w'), indent=1)
print('wrote panel-map.d/b2.json, patches.json')
