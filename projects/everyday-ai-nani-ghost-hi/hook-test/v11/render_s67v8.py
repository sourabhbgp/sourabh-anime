"""v8 (Sourabh on full-v4: "a few frames are wrong" in the call): ONE mouth style on N6b. The reaction drawings (fear,
fear2, swallow, blink) now give only the EYES and BROWS; the mouth always comes from the mouth sheet (mouths-N6b, closed
in silence), never their own drawn frown or teeth grimace. The lip states are cleaned: each voiced run starts closed
(the k of "Kaun", the h of "Hello"), ends half (never wide -> shut in one frame), closures of 1-2 frames inside a word
filled, re-openings of 1-2 frames after a word removed. Writes out/s67-v8-picture.mp4 and out/s67-v8-mouths.txt.
v6 (qa-full-v3b #3 #4): the swallow and blink states pasted by the same eyes/brows/mouth mask (the blue rim and
the jaw stay); S7c -> N5g-hold 0.1 s after the flame-out (on the glow's first big drop). Writes out/s67-v8-picture.mp4.
v5 (qa-full-v2 #5 #6 #7 #14): N6b-fear/fear2 pasted on N6b by the eyes, brows and mouth only (N6b's blue phone rim
on his cheek and his jaw stay in every state); on the cut call N6c-panic's phone screen dims out (0.35 s) before he
drops it dark on the blanket; S7c (hands over ears) held through the dead stop to the flame-out, then N5g-hold (S7d1
dropped: it read as a side-eye). Writes out/s67-v6-picture.mp4.
v4: Beta's expression states (ART-MAP 2026-10-29) cut on the sound cues: N6a-disbelief after the call screen;
N6b-fear as the breathing on the line begins, N6b-fear2 rising through it (the whisper stays on N6b-door + mouths);
N6c-panic on the cut call; from the drop the S7 states (the phone dropped dark on the blanket): S7b terrified, S7a
flinch on the soft knock, S7b through the breath behind the door, S7c hands over ears from the first slam, S7d1 (eyes
half open, frozen) on the dead stop, N5g-hold (eyes open, lips pressed) from the diya going out. Writes
out/s67-v5-picture.mp4. v3 was: (reviews/qa-s7-v1.md): no door-leaf move (no part warps): each slam is a whole-frame camera shake growing from
3 to 8 px, decaying fast, with the threshold glow jumping; the crack light warm amber, strongest at the floor; on the
bell straight to the insert, then N6a held; the phone screen dims out before the glow dies; N6b reaction states on
the breathing (when drawn). Audio: s67-audio-v7b (the true-peak fix).
Render scenes S6 "The call: nobody speaks" and S7 "The knocking" (1080x1920, 30 fps) on the audio v5 clock
(media/voice/s67/mix_s67_v5.py; S6 starts at 66.30 global, after S5 v5), the same one camera as S5: N6a/N6b/N6c are
edits of N5g-ext (the room matches it within 1 level), normalised the same way, so the door, the threshold glow and
the camera carry straight on from S5.
  0.00   S5's last state held (his relief face, the threshold glow); the phone buzzes on his chest (1 px tremble)
  1.70   on the bell: N6a, the phone turned over, lit, his frozen face
  3.00   the insert: PVn with our own incoming-call screen ("Nani", "Incoming call", her photo), a slow push
  5.25   N6a again; 5.55 he answers: N6b, phone at his ear, an eased push to his face; mouths-N6b on "Hello...? Kaun?"
         and the whispered "Hello...?", closed through the breathing on the line
  T_DROP N6c (the phone dropped on his chest, his head turned to the door, mouth closed), the camera eases back to the
         door framing for the knocks; three soft knocks, then eight slams: the door region jolts 2 to 4 px and the frame
         shakes 1 to 2 px on each, a hairline of light flickers at the latch gap; it stops dead
  T_K1   the one soft bangle knock (a 1 px door jolt); the breath behind the door: a very slow creep toward it;
         fourteen slams (cracks on 5, 9, 13: light at the gap); the dead stop: hard stillness; T_FLAME the glow dies
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s67.py [--frames 70.0,85.5]
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

H = Path(__file__).resolve().parent
P = H.parents[1]
sys.path.insert(0, str(H))
import render_s5v6 as R5  # noqa: E402  (S5 v6: plates, glow, zones, camera helpers)
import ui_v112 as UI  # noqa: E402

R5.BIG_G = R5.grade(R5.BIG)  # (render_s5v5 sets it lazily in its own frame_at)

sys.path.insert(0, str(P / "media/voice/s67"))
sys.path.insert(0, str(P / "media/voice/s5"))
_spec = importlib.util.spec_from_file_location("mix_s67_v7", P / "media/voice/s67/mix_s67_v7.py")  # v7 clock (= v7b)
M6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M6)

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
T0 = 66.30
G = lambda x: T0 + x  # noqa: E731
END = G(M6.LEN)
SLAMS = list(M6.SLAM_T)  # v7: fourteen slams getting faster; the frame cracks under slams 5, 9 and 13
SLAM_PX = list(np.linspace(3.0, 8.0, len(SLAMS)))  # whole-frame shake, growing
CRACKS = {4, 8, 12}
PV_IN, PV_OUT = G(1.70), G(4.10)  # v3: on the bell straight to the insert; then N6a held 1.75 s to the answer


def ext_norm(n, mouth=None):
    """an N5g-ext-sized drawing at N5g's scale with N5g's 36 px left crop (as render_s5v5._big)"""
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    if mouth is not None:
        (x, y, s), m = mouth
        m = m if m.size == (s, s) else m.resize((s, s), Image.LANCZOS)
        im.paste(m, (x, y), m)
    sc = 2160 / 2057
    im = im.resize((round(im.size[0] * sc), round(im.size[1] * sc)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)[:, 36:].copy()
    E = 5
    a[:E] = a[E]; a[:, -E:] = a[:, -E - 1:-E]; a[-E:] = a[-E - 1]
    return a


def mouths(n):
    b = json.loads((ART / f"mouths/{n}/box.json").read_text())["box"]
    return tuple(b), [Image.open(ART / f"mouths-{n}-{i}.png").convert("RGBA") for i in range(4)]


MB6, MC6 = mouths("N6b"), mouths("N6c")
N6A = ext_norm("N6a")
N6B = {i: ext_norm("N6b", (MB6[0], MB6[1][i])) for i in range(4)}


def face_edit(n, mouth=None):
    """an N6b face edit (eyes to the door, the swallow, the blink): its FACE only on N6b (ART-MAP: paste the face
    region only), with an optional mouth state on top"""
    base = Image.open(ART / "N6b-hd.png").convert("RGB")
    ed = Image.open(ART / f"{n}-hd.png").convert("RGB")
    yy0, xx0 = np.mgrid[0:base.size[1], 0:base.size[0]].astype(np.float32)
    m = ((((xx0 - 1290) / 215) ** 2 + ((yy0 - 1690) / 265) ** 2) < 1).astype(np.float32)
    m = R5.gaussian_filter(m, 12)[..., None]
    a = np.asarray(base).astype(np.float32) * (1 - m) + np.asarray(ed).astype(np.float32) * m
    im = Image.fromarray(a.round().astype(np.uint8))
    if mouth is not None:
        (x, y, sz), mm = mouth
        mm = mm if mm.size == (sz, sz) else mm.resize((sz, sz), Image.LANCZOS)
        im.paste(mm, (x, y), mm)
    return ext_norm_img(im)


def ext_norm_img(im):
    sc = 2160 / 2057
    im = im.resize((round(im.size[0] * sc), round(im.size[1] * sc)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)[:, 36:].copy()
    E = 5
    a[:E] = a[E]; a[:, -E:] = a[:, -E - 1:-E]; a[-E:] = a[-E - 1]
    return a


HAS_REACT = all((ART / f"N6b-{k}-hd.png").exists() for k in ("door", "swallow", "blink"))
if HAS_REACT:
    N6B_DOOR = {i: face_edit("N6b-door", (MB6[0], MB6[1][i])) for i in range(4)}  # eyes to the door (+ his whisper)
    N6B_SW = face_edit("N6b-swallow")
    N6B_BL = face_edit("N6b-blink")
# QA s7-v1 #2: reactions cut on the sound cues through the breathing on the line
B_ = lambda x: G(x)  # noqa: E731
N6A_DIS = ext_norm("N6a-disbelief")
_yy6, _xx6 = np.mgrid[0:N6B[0].shape[0], 0:N6B[0].shape[1]].astype(np.float32)
_FEAT = [((1270.0, 1755.0), (42.0, 28.0)), ((1365.0, 1752.0), (42.0, 28.0)),   # eyes
         ((1272.0, 1728.0), (48.0, 16.0)), ((1368.0, 1725.0), (42.0, 16.0)),   # brows
         ((1320.0, 1830.0), (48.0, 20.0))]                                     # mouth
_FM = np.zeros(_yy6.shape, np.float32)
for (_cx, _cy), (_rx, _ry) in _FEAT:
    _FM = np.maximum(_FM, ((((_xx6 - _cx) / _rx) ** 2 + ((_yy6 - _cy) / _ry) ** 2) < 1).astype(np.float32))
_FM = R5.gaussian_filter(_FM, 4)[..., None]
N6B_FEAR = N6B[0] * (1 - _FM) + ext_norm("N6b-fear") * _FM
N6B_FEAR2 = N6B[0] * (1 - _FM) + ext_norm("N6b-fear2") * _FM
if HAS_REACT:  # v6: the swallow and the blink by the same mask (they were whole-face pastes: the rim switched off)
    N6B_SW = N6B[0] * (1 - _FM) + N6B_SW * _FM
    N6B_BL = N6B[0] * (1 - _FM) + N6B_BL * _FM
# v8: eyes and brows only from the reaction drawings; the mouth from the sheet
_FEB = np.zeros(_yy6.shape, np.float32)
for (_cx, _cy), (_rx, _ry) in _FEAT[:4]:
    _FEB = np.maximum(_FEB, ((((_xx6 - _cx) / _rx) ** 2 + ((_yy6 - _cy) / _ry) ** 2) < 1).astype(np.float32))
_FEB = R5.gaussian_filter(_FEB, 4)[..., None]
RX = {"fear": ext_norm("N6b-fear"), "fear2": ext_norm("N6b-fear2")}
if HAS_REACT:
    RX["swallow"], RX["blink"] = face_edit("N6b-swallow"), face_edit("N6b-blink")
N6C_PANIC = ext_norm("N6c-panic")
S7 = {n: ext_norm(n) for n in ("S7a", "S7b", "S7c", "N5g-hold")}
S7_SCHED = [(G(M6.T_DROP), G(M6.T_K1), "S7b"), (G(M6.T_K1), G(M6.T_K1) + 0.6, "S7a"),
            (G(M6.T_K1) + 0.6, G(M6.T_POUND), "S7b"), (G(M6.T_POUND), G(M6.T_FLAME) + 0.1, "S7c"),
            (G(M6.T_FLAME) + 0.1, 1e9, "N5g-hold")]
REACT = [(B_(M6.T_BREATH), B_(M6.T_BREATH) + 0.75, "fear"),            # the breathing on the line: fear
         (B_(M6.T_BREATH) + 0.75, B_(M6.T_BREATH) + 1.25, "swallow"),   # the breath begins: he swallows
         (B_(M6.T_CLINK), B_(M6.T_WHISPER) + 1.2, "door"),              # the bangle clink: eyes slide to the door
         (B_(M6.T_WHISPER) + 1.2, B_(M6.T_WHISPER) + 1.3, "blink"),     # the breath answers his whisper: a blink
         (B_(M6.T_WHISPER) + 1.3, B_(M6.T_CUT) - 1.1, "fear2"),        # fear rising

         (B_(M6.T_CUT) - 1.1, B_(M6.T_CUT) - 0.55, "swallow"),         # the breath comes closer: he swallows
         (B_(M6.T_CUT) - 0.55, B_(M6.T_CUT), "fear2")]


def n6b_plate(t):
    if HAS_REACT:
        for t0, t1, k in REACT:
            if t0 <= t < t1:
                if k == "door":
                    return N6B_DOOR[mouth6(t)]
                return N6B[mouth6(t)] * (1 - _FEB) + RX[k] * _FEB  # v8: one mouth style
    return N6B[mouth6(t)]
N6C = ext_norm("N6c", (MC6[0], MC6[1][0]))  # mouth closed (he does not speak in S7)
# N6c's lit phone screen on his chest (the bright cold pixels in the lower right): dimmed out before the glow dies
_Lc = N6C.mean(2)
_cold = (N6C[..., 2] - N6C[..., 0]) > 25
_yy6, _xx6 = np.mgrid[0:N6C.shape[0], 0:N6C.shape[1]]
_box = (_xx6 > 1060) & (_xx6 < 1320) & (_yy6 > 1960) & (_yy6 < 2220)
SCREEN_C = R5.gaussian_filter(((_Lc > 55) & _cold & _box).astype(np.float32), 2)
SCREEN_C = np.clip(R5.gaussian_filter(SCREEN_C, 14) * 2.5, 0, 1)  # the screen and its glow
# QA v4b hands F1: the dimming darkened his fingers lying on the screen: his skin (warm pixels, grown 3 px) is cut out
_skin = R5.gaussian_filter(((N6C[..., 0] - N6C[..., 2] > 12) & _box).astype(np.float32), 1.5) > 0.05
from scipy.ndimage import binary_dilation  # noqa: E402
_skin = binary_dilation(_skin, iterations=1)
SCREEN_C = (SCREEN_C * (1 - R5.gaussian_filter(_skin.astype(np.float32), 0.7)))[..., None]

# ---------------------------------------------------------------- the threshold glow (S5's), and its death
GLOW = np.zeros_like(N6A)
GLOW[:2160, :1440] = R5.GLOW_N


def glow_level(t, fi):
    tf = G(M6.T_FLAME)
    if t < tf:
        return 1.0 + 0.03 * np.sin(fi * 0.7)
    u = (t - tf) / 0.40  # it flickers and goes out
    if u >= 1:
        return 0.0
    rng = np.random.default_rng(9900 + fi)
    return max(0.0, (1 - u) * (0.6 + 0.6 * rng.random()))


# ---------------------------------------------------------------- the door's jolts on the slams
DOORZ = np.zeros_like(N6A[..., :1])
DOORZ[:2160, :1440] = R5.gaussian_filter(R5.DOOR.astype(np.float32), 3)[..., None]
GAPLINE = np.zeros_like(N6A[..., :1])
_yy, _xx = np.mgrid[0:2160, 0:1440].astype(np.float32)
GAPLINE[:2160, :1440] = (np.exp(-((_xx - 770) / 3.0) ** 2) * ((_yy > 450) & (_yy < 1495))
                         * np.clip((_yy - 450) / 1045.0, 0, 1) ** 1.5)[..., None]  # strongest at the floor
AMBER = np.array([235.0, 150.0, 60.0], np.float32)
# QA s8-v2 #4: the door's outline must read under the dark grade: a faint cold edge light on the frame and the leaf
# (the drawing's own edges inside the door zone, thin), added before the night grade
_Ld = N6A.mean(2)
_gx = np.zeros_like(_Ld); _gy = np.zeros_like(_Ld)
_gx[:, 1:-1] = _Ld[:, 2:] - _Ld[:, :-2]; _gy[1:-1] = _Ld[2:] - _Ld[:-2]
_edge = np.clip(np.hypot(_gx, _gy) / 12.0, 0, 1)
_dz = np.zeros_like(_Ld)
_dz[400:1520, 690:1230] = 1
_edge = R5.gaussian_filter(_edge * R5.gaussian_filter(_dz, 8), 1.0)
DOOR_EDGE = (_edge[..., None] * np.array([42.0, 54.0, 64.0], np.float32))


def hits(t):
    """(frame dx, frame dy, glow jump, crack light) for the slam this frame belongs to (no part of the drawing moves
    on its own: the whole frame shakes)"""
    for i, sl in enumerate(SLAMS):
        n = round((t - G(sl)) * FPS)
        if 0 <= n < 4:
            k = [1.0, -0.55, 0.28, -0.1][n]
            rng = np.random.default_rng(int(sl * 1000))
            ang = rng.uniform(0, 2 * np.pi)
            return (SLAM_PX[i] * k * np.cos(ang), SLAM_PX[i] * k * np.sin(ang), max(0.0, [0.5, 0.25, 0.1, 0.0][n]),
                    ([1.0, 0.4, 0.15, 0.0][n] if i in CRACKS else 0.0))
    return (0.0, 0.0, 0.0, 0.0)


def jolt(a, dx, dy):
    if not dx and not dy:
        return a
    sh = np.roll(np.roll(a, int(round(dy)), 0), int(round(dx)), 1)
    return a * (1 - DOORZ) + sh * DOORZ


# ---------------------------------------------------------------- the incoming-call insert (PVn, our own UI)
def incoming_ui(w=720, h=1560):
    import matplotlib
    fonts = Path(matplotlib.__file__).parent / "mpl-data/fonts/ttf"
    f = lambda nm, px: ImageFont.truetype(str(fonts / nm), px)  # noqa: E731
    im = Image.new("RGBA", (w, h), (12, 14, 20, 255))
    d = ImageDraw.Draw(im)
    tm = f("DejaVuSans-Bold.ttf", 34)
    d.text((44, 44), "3:12 AM", font=tm, fill=(225, 228, 236))  # v6 (Sourabh): the time on our UI
    for txt, y, font, col in (("Incoming call", 210, f("DejaVuSans.ttf", 44), (170, 175, 190)),
                              ("Nani", 280, f("DejaVuSans-Bold.ttf", 96), (240, 242, 248))):
        tw = d.textlength(txt, font=font)
        d.text(((w - tw) / 2, y), txt, font=font, fill=col)
    im.alpha_composite(UI.avatar("Nani", 280), ((w - 280) // 2, 470))
    d.ellipse([120, h - 330, 270, h - 180], fill=(220, 55, 50))
    d.ellipse([w - 270, h - 330, w - 120, h - 180], fill=(60, 190, 95))
    return im


_pv = Image.open(ART / "PVn-hd.png").convert("RGB")
_scr = UI.find_screen(_pv, (int(_pv.size[0] * 0.5), int(_pv.size[1] * 0.45)))
_q0 = np.array(_scr, float)
_c = _q0.mean(0)
_scr = [tuple(_c + (p - _c) * 1.03) for p in _q0]
PVN = np.asarray(UI.place(_pv, incoming_ui(), _scr)).astype(np.float32)
PV_C = tuple(np.mean(_scr, 0))

# ---------------------------------------------------------------- lip flap
SR = M6.SR
def clean(st):
    """v8: onset closed, end half, 1-2 frame closures inside a word filled, 1-2 frame re-openings removed"""
    st = np.array(st).copy()
    n = len(st)
    i = 0
    while i < n:  # fill short closures between two open runs
        if st[i] == 0 and i > 0 and st[i - 1] > 0:
            j = i
            while j < n and st[j] == 0:
                j += 1
            if j < n and j - i <= 2:
                st[i:j] = 1
            i = j
        else:
            i += 1
    runs, i = [], 0
    while i < n:
        if st[i] > 0:
            j = i
            while j < n and st[j] > 0:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    for a, b in runs:
        if b - a <= 2 and a > 0:  # a short re-opening (a breath, a fading tail): stays closed
            st[a:b] = 0
            continue
        st[a] = 0
        st[b - 1] = min(st[b - 1], 1)
    return st


LIP = {"hello": (G(M6.T_HELLO), clean(R5.states(M6.dec(*M6.HELLO), start_closed=0.45))),
       "whisper": (G(M6.T_WHISPER), clean(R5.states(M6.dec(*M6.WHISPER))))}


def mouth6(t):
    for t0, st in LIP.values():
        i = int(np.floor((t - t0) * FPS + 1e-6))
        if 0 <= i < len(st):
            return int(st[i])
    return 0


# ---------------------------------------------------------------- one camera (S5's)
Z_DOOR = 1.12


def door_cam(z):
    return (z,) + R5.at(z, R5.FACE_B, R5.BF_FRAME)


def face_cam(z):
    return (z,) + R5.at(z, R5.FACE_B, (600.0, 1100.0))


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def cam(t):
    z_end = R5.cam(R5.END - 1 / FPS)[0]
    ans = G(M6.T_ANSWER)
    if t < ans:  # S5's end framing creeping on
        return door_cam(z_end + BEAT_PUSH + 0.02 * (t - T0) / (ans - T0))  # (on from the time-passing beat's push)
    if t < G(M6.T_DROP):  # onto his face for the call
        u = R5.ease((t - ans) / 1.0)
        c0 = door_cam(z_end + BEAT_PUSH + 0.02)
        c1 = face_cam(1.30 + 0.03 * max(0.0, t - ans - 1.0) / (G(M6.T_DROP) - ans))
        return mix(c0, c1, u)
    u = R5.ease((t - G(M6.T_DROP)) / 0.8)  # back to the door for the knock
    c1 = face_cam(1.33)
    te = min(t, G(M6.T_STOP))  # a very slow creep toward the door through the breath and the slams; dead still after
    z = Z_DOOR + 0.07 * max(0.0, (te - G(M6.T_K1)) / (G(M6.T_STOP) - G(M6.T_K1)))
    c2 = (z,) + R5.at(z, R5.FACE_B, (R5.BF_FRAME[0] + 40 * (z - Z_DOOR) / 0.07, R5.BF_FRAME[1] + 60 * (z - Z_DOOR) / 0.07))
    return mix(c1, c2, u)


S5_LAST = None
BEAT_PUSH = 0.03  # the time-passing beat (render_beat.py) pushes this much before S6
N5P = ext_norm("N5p")  # v6: he is asleep on his side (the beat's end state); the phone lights beside him on the buzz
_yp, _xp = np.mgrid[0:N5P.shape[0], 0:N5P.shape[1]].astype(np.float32)
PHONE_P = (1135.0, 1849.0)  # the phone on the pillow in N5p (norm px)
PHONE_GLOW = (np.exp(-(((_xp - PHONE_P[0]) / 70.0) ** 2 + ((_yp - PHONE_P[1]) / 45.0) ** 2)) * 1.0
              + np.exp(-(((_xp - PHONE_P[0]) / 220.0) ** 2 + ((_yp - PHONE_P[1]) / 150.0) ** 2)) * 0.35)[..., None] \
    * np.array([110.0, 135.0, 165.0], np.float32)


def frame_at(t, fi):
    global S5_LAST
    if PV_IN <= t < PV_OUT:  # the insert
        u = (t - PV_IN) / (PV_OUT - PV_IN)
        return R5.view(PVN, 1.18 + 0.06 * R5.ease(u), PV_C[0], PV_C[1])
    if t < G(M6.T_BELL):  # S5's last state, the phone buzzing under his hand
        z, cx, cy = cam(t)
        lit = R5.ease((t - G(M6.T_BUZZ)) / 0.12) if t >= G(M6.T_BUZZ) else 0.0  # the phone lights on the buzz
        a = N5P + PHONE_GLOW * lit
        tr = 1.0 if abs(((t - G(M6.T_BUZZ)) % 0.6)) < 0.35 and t >= G(M6.T_BUZZ) else 0.0
        return R5.view(R5.grade(a), z, cx + tr * (fi % 2 - 0.5) * 1.2, cy)
    if t < G(M6.T_ANSWER):  # (after the insert) N6a: disbelief at the call screen
        a = N6A_DIS
    elif t < G(M6.T_CUT):
        a = n6b_plate(t)
    elif t < G(M6.T_DROP):  # the call cut: panic
        a = N6C_PANIC
    else:
        a = next(S7[n] for t0, t1, n in S7_SCHED if t0 <= t < t1)
    fdx, fdy, gj, fl = hits(t)
    if t >= G(M6.T_BELL):
        a = a + DOOR_EDGE
    a = a + GLOW * glow_level(t, fi) * (1 + gj)  # the threshold glow jumps on each slam
    if fl:
        a = a + GAPLINE * AMBER * 0.45 * fl  # the crack light: warm amber (the diya's), strongest near the floor
    if G(M6.T_CUT) <= t < G(M6.T_DROP):  # v5: N6c-panic's screen dims out before the drop (dark on the blanket after)
        k = R5.ease((t - G(M6.T_CUT)) / (G(M6.T_DROP) - G(M6.T_CUT)))
        if k > 0:
            a = a * (1 - SCREEN_C * k) + a * SCREEN_C * k * 0.12
    z, cx, cy = cam(t)
    s = (H_ / 2160) * z
    return R5.view(R5.grade(a), z, cx - fdx / s, cy - fdy / s)


def finish(f, fi):
    rng = np.random.default_rng(8800_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    ap.add_argument("--until", type=float, help="render only up to this global time (S6 alone: S7 waits for its audio)")
    args = ap.parse_args()
    f0, f1 = round(T0 * FPS), round((args.until or END) * FPS)
    if args.frames:
        d = OUT / "frames" / "s67v8"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s67-v8-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s67-v8-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            if G(M6.T_ANSWER) <= t < G(M6.T_DROP):
                fh.write(f"{fi} {t:.3f} N6b {mouth6(t)}\n")
    print("wrote", dst)


if __name__ == "__main__":
    main()
