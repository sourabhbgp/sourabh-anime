"""Render scenes S6 "The call: nobody speaks" and S7 "The knocking" (1080x1920, 30 fps) on the audio v5 clock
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
_spec = importlib.util.spec_from_file_location("mix_s67_v7", P / "media/voice/s67/mix_s67_v7.py")  # the approved v7
M6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M6)

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
T0 = 66.30
G = lambda x: T0 + x  # noqa: E731
END = G(M6.LEN)
SLAMS = list(M6.SLAM_T)  # v7: fourteen slams getting faster; the frame cracks under slams 5, 9 and 13
SLAM_PX = list(np.linspace(2.0, 4.0, len(SLAMS)))
CRACKS = {4, 8, 12}
PV_IN, PV_OUT = G(3.00), G(5.25)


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
N6C = ext_norm("N6c", (MC6[0], MC6[1][0]))  # mouth closed (he does not speak in S7)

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
GAPLINE[:2160, :1440] = (np.exp(-((_xx - 770) / 3.0) ** 2) * ((_yy > 450) & (_yy < 1495)))[..., None]


def hits(t):
    """(door dx, door dy, frame dx, frame dy, gap flicker) for the slam or soft knock this frame belongs to"""
    for i, s in enumerate(SLAMS):
        n = round((t - G(s)) * FPS)
        if 0 <= n < 3:
            k = [1.0, -0.5, 0.2][n]
            rng = np.random.default_rng(int(s * 1000))
            fl = (1.0 if n == 0 else 0.35) if i in CRACKS else 0.0  # light at the gap only on the cracks
            return (SLAM_PX[i] * k, SLAM_PX[i] * 0.35 * k * rng.choice([-1, 1]), 1.2 * k * rng.choice([-1, 1]),
                    0.8 * k, fl)
    n = round((t - G(M6.T_K1)) * FPS)  # the one soft knock with the bangle chime
    if 0 <= n < 2:
        return (1.0 * (1 - n), 0.0, 0.0, 0.0, 0.0)
    return (0.0, 0.0, 0.0, 0.0, 0.0)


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
LIP = {"hello": (G(M6.T_HELLO), R5.states(M6.dec(*M6.HELLO), start_closed=0.45)),
       "whisper": (G(M6.T_WHISPER), R5.states(M6.dec(*M6.WHISPER)))}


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
        return door_cam(z_end + 0.02 * (t - T0) / (ans - T0))
    if t < G(M6.T_DROP):  # onto his face for the call
        u = R5.ease((t - ans) / 1.0)
        c0 = door_cam(z_end + 0.02)
        c1 = face_cam(1.30 + 0.03 * max(0.0, t - ans - 1.0) / (G(M6.T_DROP) - ans))
        return mix(c0, c1, u)
    u = R5.ease((t - G(M6.T_DROP)) / 0.8)  # back to the door for the knock
    c1 = face_cam(1.33)
    te = min(t, G(M6.T_STOP))  # a very slow creep toward the door through the breath and the slams; dead still after
    z = Z_DOOR + 0.07 * max(0.0, (te - G(M6.T_K1)) / (G(M6.T_STOP) - G(M6.T_K1)))
    c2 = (z,) + R5.at(z, R5.FACE_B, (R5.BF_FRAME[0] + 40 * (z - Z_DOOR) / 0.07, R5.BF_FRAME[1] + 60 * (z - Z_DOOR) / 0.07))
    return mix(c1, c2, u)


S5_LAST = None


def frame_at(t, fi):
    global S5_LAST
    if PV_IN <= t < PV_OUT:  # the insert
        u = (t - PV_IN) / (PV_OUT - PV_IN)
        return R5.view(PVN, 1.18 + 0.06 * R5.ease(u), PV_C[0], PV_C[1])
    if t < G(M6.T_BELL):  # S5's last state, the phone buzzing under his hand
        if S5_LAST is None:
            S5_LAST = R5.pad(R5.grade(R5.door_plate(R5.END - 1 / FPS, fi)
                                      * (1 - R5.M_R) + R5.RM[0] * R5.M_R))
        z, cx, cy = cam(t)
        tr = 1.0 if abs(((t - G(M6.T_BUZZ)) % 0.6)) < 0.35 and t >= G(M6.T_BUZZ) else 0.0
        return R5.view(S5_LAST, z, cx + tr * (fi % 2 - 0.5) * 1.2, cy)
    if t < G(M6.T_ANSWER):
        a = N6A
    elif t < G(M6.T_DROP):
        a = N6B[mouth6(t)]
    else:
        a = N6C
    a = a + GLOW * glow_level(t, fi)
    ddx, ddy, fdx, fdy, fl = hits(t)
    a = jolt(a, ddx, ddy)
    if fl:
        a = a + GAPLINE * np.array([60.0, 66.0, 80.0], np.float32) * fl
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
        d = OUT / "frames" / "s67"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s67-v2-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s67-v2-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            if G(M6.T_ANSWER) <= t < G(M6.T_DROP):
                fh.write(f"{fi} {t:.3f} N6b {mouth6(t)}\n")
    print("wrote", dst)


if __name__ == "__main__":
    main()
