#!/usr/bin/env python3
"""Block B cut specs, rebuild v2 (BRIEF-rebuild-v2.md). Usage: .venv-parler/bin/python cuts_b.py [CUT ...] (no args = all).
Every frame is a pure function of f (also outside 0..n-1: handles.py asks for 12 handle frames each side).
Camera: motion.cam_keys (eased, residual drift; linear entry/exit on hard cuts) + motion.view. Lights, dust, fan,
grade and our layers are applied to the plate BEFORE the camera so they ride the move. Only code-only items of
MOTION-DESIGN section 4 are built (no matte, no new drawing); see NOTES-B.md for what is skipped and why."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_b import *
import phone_b as PHONE

def N(cid): return TL[cid]['frames']
def G(cid, f): return TL[cid]['start_frame'] + f          # film frame
def fbn(n):
    return fb(n + '-n') if os.path.exists(os.path.join(FB, n + '-n.png')) else fb(n)
def xf(a, b, f, f0, k=10):
    u = clamp((f - f0) / k); return a if u <= 0 else (b if u >= 1 else a * (1 - u) + b * u)

def cam(cid, f, keys, entry='linear', exit='linear', **kw):
    """keys = [(frame, zoom, cx, cy)]; frame 'n' = the cut's last frame."""
    n = N(cid); ks = [(n - 1 if k[0] == 'n' else k[0],) + tuple(k[1:]) for k in keys]
    return M.cam_keys(f, ks, entry=entry, exit=exit, **kw)
def shot(img, zc): return M.view(img, *zc)

# ---- mouths (lip flap)
MOUTH = {}
MOUTHSRC = {'S3-02c': 'S3-02'}  # S3-02c is the end of the old S3-02: same drawing, same mouths
def with_mouth(cid, img, f, who):
    m = MOUTH.get(cid)
    if not m: return img
    s = mouth_state(cid, f, who) if 0 <= G(cid, f) < len(flap_states()) else 0
    a = m[s]; al = a[..., 3:4] / 255.0
    return img * (1 - al) + a[..., :3] * al
def load_mouths(cid):
    d = os.path.join(CUTS, MOUTHSRC.get(cid, cid), 'mouths')
    if os.path.exists(os.path.join(d, 'm1.png')):
        MOUTH[cid] = [np.asarray(Image.open(os.path.join(d, 'm%d.png' % k)).convert('RGBA'), np.float32) for k in (0, 1, 2, 3)]

def paste(img, rgba_):
    al = rgba_[..., 3:4] / 255.0; return img * (1 - al) + rgba_[..., :3] * al
_rgba = {}
def rgba(path):
    if path not in _rgba: _rgba[path] = np.asarray(Image.open(path).convert('RGBA'), np.float32)
    return _rgba[path]

# ---- S3 colour: bloom 0.10 by day, then the grade ramp that starts in S3-03 on "Rakh do wahin" (t=1.55) and runs on
# the FILM clock through S3-04 into S3-05: saturation 1.00 to 0.94, warmth -3 %, bloom 0.10 to 0.05 over 2.8 s.
G_RAMP0 = TL['S3-03']['start_frame'] + 37; G_RAMPN = 67
def s3_colour(img, cid, f):
    u = M.ease(clamp((G(cid, f) - G_RAMP0) / G_RAMPN))
    out = M.bloom(img, 0.10 - 0.05 * u)
    return M.grade(out, sat=1.0 - 0.06 * u, warm=-0.03 * u) if u > 0 else out

def fan_layer(img, f, plate_name, cx, cy, rx, ry, tilt=0.0, tps=2.2):
    """FAN (3.9) in code: ceiling colour sampled in a ring just outside the sweep ellipse."""
    key = ('fanc', plate_name)
    if key not in _rgba:
        yy, xx = np.mgrid[0:PH, 0:PW]; d = ((xx - cx) / (rx * 1.25)) ** 2 + ((yy - cy) / (ry * 1.6)) ** 2
        ring = (d > 1.0) & (d < 1.6); _rgba[key] = np.median(img[ring], 0)
    return M.fan(img, f, cx, cy, rx, ry, _rgba[key], tps=tps, tilt=tilt)

# =========================================================================================== S3 the sweets
@cut('S3-01')
def s3_01(f):
    # door region of S3-01-b HARD-swapped onto S3-01-norang on the latch (event f2); WEDGE: daylight sweeps across the
    # floor toward him over 14 f (fast ease-out) and stops short of his feet; the doorway alone starts at bloom 0.35
    # and settles to 0.15 over 14 f as she steps in (event f19). No plane, no blur on him.
    a = fb('S3-01-norang'); b = fb('S3-01-b'); m = feather_box(330, 60, 700, 800, 20)
    img = a * (1 - m) + b * m if f >= 2 else a.copy()
    if f >= 2:
        u = M.ease_fast(clamp((f - 2) / 14))
        img = M.wedge(img, hinge=((430, 720), (520, 748)), latch=((600, 712), (1000, 768)), open_u=u, amt=0.30, blur_px=10)  # clipped to the bare floor band between the threshold and the coffee table (checked by amplified difference: no light on the table, plant or mug)
        door = feather_box(395, 100, 615, 735, 18)
        amt = 0.35 if f < 19 else 0.35 - 0.20 * M.ease_fast(clamp((f - 19) / 14))
        img = img + (M.bloom(img, amt) - img) * door
    img = s3_colour(img, 'S3-01', f)
    return shot(img, cam('S3-01', f, [(0, 1.0, 0.5, 0.5), ('n', 1.05, 0.42, 0.48)]))

@cut('S3-02')
def s3_02(f):
    # her line 'Lo beta, mandir ka prasad' with lip flap; push to her (no PLX: his shoulder is not in this drawing)
    img = with_mouth('S3-02', fb('S3-02-v2-norang'), f, 'MUMMY')
    img = s3_colour(img, 'S3-02', f)
    return shot(img, cam('S3-02', f, [(0, 1.0, 0.50, 0.45), ('n', 1.06, 0.53, 0.38)]))

@cut('S3-02b')
def s3_02b(f):
    # PLACEHOLDER (no drawing for this beat): close framing of him in S3-01-b; DUST in the window shaft beside him;
    # the drift continues S3-02's direction (right and in)
    img = dust(fb('S3-01-b').copy(), G('S3-02b', f), (1020, 120, 1560, 520), n=10, op=0.40)
    img = s3_colour(img, 'S3-02b', f)
    return shot(img, cam('S3-02b', f, [(0, 1.90, 0.795, 0.33), ('n', 1.98, 0.805, 0.31)]))

@cut('S3-02c')
def s3_02c(f):
    # her last second of joy: a slow push, BLOOM 0.10, lip flap on '...kaju katli bhi laayi hoon'
    img = with_mouth('S3-02c', fb('S3-02-v2-norang'), f, 'MUMMY')
    img = s3_colour(img, 'S3-02c', f)
    return shot(img, cam('S3-02c', f, [(0, 1.30, 0.53, 0.35), ('n', 1.36, 0.53, 0.33)]))

@cut('S3-03')
def s3_03(f):
    # lip flap; the grade ramp starts at t=1.55 (PLX on her shoulder needs a matte: not built)
    img = with_mouth('S3-03', fb('S3-03'), f, 'BETA')
    img = s3_colour(img, 'S3-03', f)
    return shot(img, cam('S3-03', f, [(0, 1.0, 0.55, 0.45), ('n', 1.05, 0.62, 0.40)]))

@cut('S3-04')
def s3_04(f):
    # the settle lands exactly on the tap (event f18) with an ease-out, then DEAD STILL; the box HARD-swaps to down on
    # the tap (two drawings; no ghost). Contact shadow skipped: a code pool would darken the box (needs a box matte)
    img = (fb('S3-04-b') if f >= 18 else fb('S3-04')).copy()
    img = s3_colour(img, 'S3-04', f)
    return shot(img, cam('S3-04', f, [(0, 1.03, 0.5, 0.5), (18, 1.00, 0.5, 0.5)], entry='linear', exit='ease', still=True))

@cut('S3-05')
def s3_05(f):
    # pull 1.45 to 1.00; the room has opened by his far laugh; DUST in the far window
    # shaft near him; the grade has settled at 0.94; her face stays sharp
    img = fb('S3-05-nb').copy()
    # FAN dropped: the drawn blades are not in one plane (no sweep ellipse fits the tips); needs art (clean ceiling)
    img = dust(img, G('S3-05', f), (230, 240, 520, 620), n=9, op=0.40)
    img = s3_colour(img, 'S3-05', f)
    return shot(img, cam('S3-05', f, [(0, 1.45, 0.73, 0.30), (48, 1.0, 0.5, 0.5)], exit='ease'))

# =========================================================================================== S4 the wishes
_q = {}
def wishes(f, cards, die_from=None):
    """S4-03-wishes.png: our lock screen corner-pinned inside her phone. die_from: the screen goes black over 6 f."""
    base = fb('S4-03-wishes')
    if 'qw' not in _q: _q['qw'] = PHONE.find_screen(base, (700, 440, 1020, 860), thr=170)
    m, q = _q['qw']
    on = PHONE.pin(base, PHONE.lock_screen(cards, t0=10, gap=20, dur=10), m, q)
    if die_from is None or f < die_from: return on
    off = PHONE.pin(base, PHONE.lock_screen(0, off=0), m, q)
    u = M.ease(clamp((f - die_from) / 6))
    return on * (1 - u) + off * u

def s4_bloom(img): return M.bloom(img, 0.05)

@cut('S4-01')
def s4_01(f):
    # first half of the merged wishes shot: each card arrives over 10 f (soft in-out) inside her phone; slow push.
    # The planned shallow focus (room at blur 3 behind the phone) needs a hands/phone matte: not built
    img = s4_bloom(wishes(f, f))
    return shot(img, cam('S4-01', f, [(0, 1.30, 0.51, 0.66), ('n', 1.36, 0.51, 0.64)]))

@cut('S4-02')
def s4_02(f):
    # the smile grows by a HARD cut of S4-02-b-w's face features at frame 42; SCRL breathe: her phone's light on her
    # face
    img = fb('S4-02-fix3-w').copy()
    if f >= 42: img = paste(img, rgba(os.path.join(CUTS, 'S4-02', 'smile', 'smile-full.png')))
    # FAN dropped: the fitted sweep (rx 339) is twice the fan and the paint-over reads as a grey blotch; needs art
    img = M.scrl(img, 'S4-02', f, 1150, 330, 170, 150, colour=(225, 232, 255), amt=0.10, behaviour='breathe')
    img = s4_bloom(img)
    return shot(img, cam('S4-02', f, [(0, 1.0, 0.5, 0.5), ('n', 1.06, 0.62, 0.38)]))

@cut('S4-03')
def s4_03(f):
    # second half of the wishes shot: cards up; the side-button click (event f53) kills the screen over 6 f (SCRL die),
    # with its cool spill on her hair edge; the camera lifts from her phone to him at the window.
    # RACK (director's) needs the hand-painted front matte: not built
    img = wishes(f, 200, die_from=53)
    img = M.scrl(img, 'S4-03', f, 1280, 520, 220, 170, colour=(210, 225, 255), amt=0.08, behaviour='breathe', f_die=53)
    img = s4_bloom(img)
    return shot(img, cam('S4-03', f, [(0, 1.36, 0.51, 0.64), ('n', 1.08, 0.40, 0.40)]))

@cut('S4-04')
def s4_04(f):
    # peak: nothing added. Near-locked; exit eased into S4-05's baked 24 f dissolve
    img = s4_bloom(fb('S4-04-nb-norang'))
    return shot(img, cam('S4-04', f, [(0, 1.0, 0.5, 0.45), ('n', 1.02, 0.5, 0.42)], exit='ease'))

def s4_05_table(f):
    img = xf(fb('S4-05'), fb('S4-05-b'), f, 46, 36).copy()
    if f >= 70:
        img = dust(img, G('S4-05', f) * 0.6, (300, 120, 1300, 620), n=10, op=0.40 * M.ease(clamp((f - 70) / 14)))
    return shot(img, cam('S4-05', f, [(0, 1.04, 0.46, 0.5), ('n', 1.04, 0.54, 0.5)], entry='ease', exit='ease'))
@cut('S4-05')
def s4_05(f):
    # 1 s time dissolve in from her face (baked), the two light states crossfaded (time passing, as planned), the drift
    # never stops; DUST only in the orange shaft after the turn, at 0.6 speed; BLOOM 0.
    # SWEEP (window-bar shadows) needs a table-top matte: not built
    b = s4_05_table(f)
    if f >= 24: return b
    a = np.asarray(s4_04(N('S4-04') - 1), np.float32)
    u = M.ease(clamp(f / 23))
    return Image.fromarray(np.clip(a * (1 - u) + np.asarray(b, np.float32) * u, 0, 255).astype(np.uint8))

# =========================================================================================== S5 the scold (night)
_arch = {}
def arch_layer(s):
    """Our dark arch silhouette (code, not a drawing edit): the frame outside a round-topped opening, blur 6, scaled
    about the frame centre by s; alpha at 1920x1080 for a composite AFTER the camera (a foreground we push through)."""
    k = round(s, 3)
    if k not in _arch:
        A = Image.new('L', (W, H), 255); d = ImageDraw.Draw(A)
        hw = 0.41 * W * s; top = H * 0.5 - 0.47 * H * s; rr = hw * 0.55
        x0, x1 = W / 2 - hw, W / 2 + hw
        d.rectangle([x0, top + rr, x1, H * 3], fill=0)
        d.ellipse([x0, top, x1, top + 2 * rr], fill=0)
        _arch[k] = np.asarray(A.filter(ImageFilter.GaussianBlur(6)), np.float32)[..., None] / 255.0
    return _arch[k]

@cut('S5-01')
def s5_01(f):
    # enters by LUMA from the table (assembly); push 1.00 to 1.05 through our dark arch, which scales 1.10 to 1.35 and
    # is out of frame by t=1.0; steam on the milk. No dust, no bloom (night)
    img = steam(fb('S5-01-n-w').copy(), G('S5-01', f), 640, 470, op=0.45)
    out = np.asarray(shot(img, cam('S5-01', f, [(0, 1.0, 0.5, 0.5), ('n', 1.05, 0.56, 0.45)], entry='ease')), np.float32)
    u = M.ease(clamp(f / 24))
    if u < 1:
        a = arch_layer(1.10 + 0.25 * u)
        out = out * (1 - a) + np.array([24, 24, 30], np.float32) * a
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

@cut('S5-02')
def s5_02(f):
    # H1 (night) as the hook, push 1.00 to 1.04, steam. MISSING-MOUTHS (see notes). No flame pool: the hook has none
    img = steam(fa('H1').copy(), G('S5-02', f), 1250, 520, op=0.35)
    return shot(img, cam('S5-02', f, [(0, 1.0, 0.5, 0.5), ('n', 1.04, 0.53, 0.42)]))

@cut('S5-03')
def s5_03(f):
    # our game in the monitor; SCRL flicker on his face edge and the desk, a flash on each gunfire (events f12, f17, f47)
    img = fbn('S5-03').copy()
    img = put_screen(img, game_screen(552, 290, G('S5-03', f)), 978, 244)
    img = M.scrl(img, 'S5-03', f, 1230, 250, 110, 140, colour=(170, 200, 255), amt=0.12, behaviour='flicker', flashes='gunfire')
    img = M.scrl(img, 'S5-03', f, 1300, 600, 330, 140, colour=(170, 200, 255), amt=0.10, behaviour='flicker', flashes='gunfire')
    return shot(img, cam('S5-03', f, [(0, 1.06, 0.46, 0.45), ('n', 1.06, 0.54, 0.45)]))

@cut('S5-04')
def s5_04(f):
    # lip flap (whole cut); SCRL flicker from the monitor on the left side of his face, flash on the gunfire (f9);
    # linear entry: he is already shouting
    img = with_mouth('S5-04', fbn('S5-04-fix'), f, 'BETA')
    img = M.scrl(img, 'S5-04', f, 540, 330, 200, 230, colour=(160, 195, 255), amt=0.12, behaviour='flicker', flashes='gunfire')
    return shot(img, cam('S5-04', f, [(0, 1.0, 0.5, 0.45), ('n', 1.05, 0.4, 0.35)]))

_face = {}
def face_patch(name):
    if name not in _face: _face[name] = np.asarray(Image.open(os.path.join(CUTS, 'S5-05', 'faces', name + '-full.png')), np.float32)
    return _face[name]
@cut('S5-05')
def s5_05(f):
    # night H1 + H2's face, then a HARD cut on the hold to S5-05-b's settled face at frame 54; nothing else added
    img = paste(fa('H1'), face_patch('patch-H2' if f < 54 else 'patch-b'))
    img = steam(img, G('S5-05', f), 1250, 520, op=0.3)
    return shot(img, cam('S5-05', f, [(0, 1.0, 0.53, 0.42), ('n', 1.02, 0.53, 0.40)]))

@cut('S5-06')
def s5_06(f):
    img = steam(fa('H3a').copy(), G('S5-06', f), 560, 400, w=200, h=380, op=0.3)
    return shot(img, cam('S5-06', f, [(0, 1.0, 0.5, 0.5), ('n', 1.01, 0.5, 0.5)]))

def hook_copy(cid, src):
    """S5-07 to S5-09 reuse block A's hook clips (H3b, H3c, H4): first N frames, re-encoded, tagged bt709."""
    p = os.path.join(CUTS, src, 'out.mp4')
    if not os.path.exists(p): return False
    os.makedirs(os.path.join(CUTS, cid), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-frames:v', str(N(cid)), '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-an', os.path.join(CUTS, cid, 'out.mp4')], check=True)
    print('copied', src, '->', cid); return True

@cut('S5-07')
def s5_07(f):  # fallback only (block A's H3b clip is used)
    return shot(fa('H3b'), cam('S5-07', f, [(0, 1.0, 0.5, 0.5), ('n', 1.0, 0.5, 0.5)]))
@cut('S5-08')
def s5_08(f):
    return shot(fa('H3c'), cam('S5-08', f, [(0, 1.0, 0.5, 0.48), ('n', 1.01, 0.5, 0.52)]))
@cut('S5-09')
def s5_09(f):
    return shot(fa('H4'), cam('S5-09', f, [(0, 1.0, 0.5, 0.5), ('n', 1.0, 0.5, 0.5)]))

@cut('S5-10')
def s5_10(f):
    # peak: nothing added; the faint steam is the only other motion; near-locked
    img = steam(fb('S5-10-n-w').copy(), G('S5-10', f), 655, 470, op=0.3)
    return shot(img, cam('S5-10', f, [(0, 1.0, 0.47, 0.55), ('n', 1.02, 0.47, 0.57)]))

@cut('S5-11')
def s5_11(f):
    # the hand still, then HARD swap to the hand moving on with the click (event f24); the screen light keeps cycling
    # (SCRL flicker) and pulses on the game beep (event f14)
    img = (fbn('S5-11-b') if f >= 24 else fbn('S5-11')).copy()
    beep = M.ev('S5-11', 'beep', handles=12)
    img = M.scrl(img, 'S5-11', f, 120, 240, 380, 320, colour=(150, 190, 255), amt=0.14, behaviour='flicker', flashes=beep, flash_amt=1.2)
    img = M.scrl(img, 'S5-11', f, 1250, 720, 420, 220, colour=(150, 190, 255), amt=0.08, behaviour='flicker', flashes=beep, flash_amt=1.2)
    return shot(img, cam('S5-11', f, [(0, 1.0, 0.5, 0.5), ('n', 1.04, 0.48, 0.55)]))

@cut('S5-12')
def s5_12(f):
    # she cooks alone: flat plate, drift right, steam (no light change: it is already night)
    img = steam(fb('S5-12-fix-n-w').copy(), G('S5-12', f), 420, 630, op=0.4)
    return shot(img, cam('S5-12', f, [(0, 1.07, 0.44, 0.5), ('n', 1.07, 0.54, 0.5)]))

@cut('S5-13')
def s5_13(f):
    # the dome comes down: HARD swap on the cover sound (event f14); the push ends with the dome at the screen size and
    # place S5-14 starts with (MATCH, measured on renders: same screen width, centre within about 20 px)
    img = fbn('S5-13-fix') if f >= 14 else fbn('S5-13-b')
    return shot(img, cam('S5-13', f, [(0, 1.12, 0.5, 0.47), ('n', 1.25, 0.498, 0.40)]))

@cut('S5-14')
def s5_14(f):
    # CUT in as a MATCH on the dome; her hands set the plate (event f24) and are gone by a HARD swap at f38; his arm
    # still; SCRL flicker from the monitor on the dome and his forearm
    img = (fb('S5-14-b-v2') if f >= 38 else fb('S5-14-v2')).copy()
    img = M.scrl(img, 'S5-14', f, 790, 560, 330, 200, colour=(150, 190, 255), amt=0.10, behaviour='flicker', flashes='gunfire')
    img = M.scrl(img, 'S5-14', f, 230, 560, 260, 220, colour=(150, 190, 255), amt=0.08, behaviour='flicker', flashes='gunfire')
    return shot(img, cam('S5-14', f, [(0, 1.51, 0.472, 0.674), ('n', 1.55, 0.47, 0.67)]))

@cut('S5-16')
def s5_16(f):
    # two lights that never mix: a warm pool behind her in the doorway (lamp breath) and the monitor's flicker on his
    # side only; push 1.00 to 1.09 on her; exit eased (XD 14 f into S6-01). MISSING-MOUTHS (see notes).
    # Static shallow focus on him needs a matte: not built
    img = fb('S5-16-v2-nb').copy()
    t = G('S5-16', f) / FPS
    img = M.pool(img, 190, 470, 260, 300, colour=(255, 214, 160), amt=0.10 * M.lamp_breath(t), mode='screen')
    img = M.scrl(img, 'S5-16', f, 1330, 470, 300, 260, colour=(150, 190, 255), amt=0.10, behaviour='flicker', flashes='gunfire')
    return shot(img, cam('S5-16', f, [(0, 1.0, 0.45, 0.45), ('n', 1.09, 0.22, 0.32)], exit='ease'))

ORDER = ['S3-01', 'S3-02', 'S3-02b', 'S3-02c', 'S3-03', 'S3-04', 'S3-05', 'S4-01', 'S4-02', 'S4-03', 'S4-04', 'S4-05',
         'S5-01', 'S5-02', 'S5-03', 'S5-04', 'S5-05', 'S5-06', 'S5-07', 'S5-08', 'S5-09', 'S5-10', 'S5-11', 'S5-12',
         'S5-13', 'S5-14', 'S5-16']
HOOK = {'S5-07': 'H3b', 'S5-08': 'H3c', 'S5-09': 'H4'}
if __name__ == '__main__':
    todo = sys.argv[1:] or ORDER
    for cid in todo:
        load_mouths(cid)
        if cid in HOOK and os.environ.get('NOHOOK') is None and hook_copy(cid, HOOK[cid]): continue
        encode(cid, N(cid), CUTS_FN[cid])
