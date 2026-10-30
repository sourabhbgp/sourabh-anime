"""v4 (QA s5-v4 #1; S2 audio v3, Mummy's "Sourabh, utho!" 0.33 s longer): Y7 is Y6-ext's plate with Y7's HEAD
(hair, face, neck: a feathered ellipse) composited on it, so the room, the chair and towel, the curtain light and his
hand do not change on the Y6 to Y7 cut; "Aa raha hoon!" from 34.81; S2 ends at 37.03.
v3 (Sourabh: never any padding): no stretched or mirrored fill anywhere. Y8 and Y5 framed inside their drawn
pixels; Y6/Y7 on the art agent's outpainted Y6-ext/Y7-ext (offset from ART-MAP) when present (until then inside
their own pixels, the hand under the icon column: flagged); every frame clamped to real drawn pixels.
v2 (reviews/qa-s2-v1.md): ONE phone shot for the call-back (the Recents press, then "Calling... Nani" on the same
framing, held through the ring, cut to Y5 at 26.35); Y7 cut on "Beta" (30.30) at Y6's end framing (no zoom reset);
Beta's nervous line capped at the medium mouth; Y8, Y6, Y7 extended 240 px on the right (their last columns
stretched) and framed so his hand and phone clear Instagram's right buttons; Y8 graded down to Y4's last frame.
v1: Render scene S2 "Switched off" (1080x1920, 30 fps) on the APPROVED audio clock (media/voice/s2/mix_s2.py v2,
out/hook-plus-s2-audio-v2.wav; S2 starts at global 20.76, the picture cut at 20.80, the hook's last frame), then join
it to the hook v11.9 picture and mux the approved joined audio untouched: out/s2-v1.mp4.
Picture (global times):
  20.80 Y8 (Y4's angle, about 1.25x closer): "Nani ka number... teen baje?" with lip flap (mouths-Y8, mouth region only)
  24.30 PV: the recents list, the Nani row pressed (his tap: a press highlight and a small touch ripple)
  24.75 our own calling screen "Calling... Nani" (her small round photo, the red end button)
  25.20 Y5 phone at his ear: the ringback and the operator (no lip flap: the voice is the phone's)
  29.15 Y6 lowering it onto his chest, the pause, Mummy's off-screen line over it (a slow push)
  33.75 Y7 mouth closed (his eyes already turned toward her voice), then "Aa raha hoon!" with lip flap (mouths-Y7)
  36.70 end
Lip flap: mouth states from the DRY line (the same clip and tempo the mix uses) per frame: closed under 12% of the line's
loud level, else small / open / wide; held at least 2 frames; the gulp before "Nani" stays closed.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s2.py [--frames 21.0,22.5]
"""
import argparse
import json
import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFilter, ImageFont

H = Path(__file__).resolve().parent
P = H.parents[1]
sys.path.insert(0, str(H))
import ui_v112 as UI  # noqa: E402

_spec = importlib.util.spec_from_file_location("mix_s2_v3", P / "media/voice/s2/mix_s2_v3.py")  # v4: the clock of S2 audio v3
MS = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MS)

ART = P / "media/art/hook11"
OUT = P / "out"
FPS, W, H_ = 30, 1080, 1920
T0 = MS.T0                       # 20.76: S2's clock zero (global)
CUT = 20.80                      # the hook's last frame ends here
END = T0 + MS.LEN                # 36.70
G = {k: T0 + v for k, v in dict(b1=MS.T_B1, ring=MS.T_RING, op=MS.T_OP, mu=MS.T_MU, b2=MS.T_B2).items()}
SH = dict(y8=CUT, pv=24.15, calling=24.85, y5=26.35, y6=29.15, y7=30.30, end=END)
TAP = 24.55                       # his thumb on the Nani row

# ---------------------------------------------------------------- drawings (raw 1440 x 2560, 9:16)
def raw(n):
    return Image.open(ART / f"{n}-hd.png").convert("RGB")


def day_soft(a):
    return np.clip(255.0 * (a / 255.0) ** 0.94 * np.array([1.02, 1.0, 0.97], np.float32), 0, 255)


BOX = {"Y8": (330, 1000, 640), "Y7": (220, 990, 660)}
MOUTHS = {n: [Image.open(ART / f"mouths-{n}-{i}.png").convert("RGBA") for i in range(4)] for n in BOX}


def with_mouth(n, state, base=None):
    im = raw(n) if base is None else base.copy()
    x, y, s = BOX[n]
    m = MOUTHS[n][state]
    if m.size != (s, s):
        m = m.resize((s, s), Image.LANCZOS)
    im.paste(m, (x, y), m)
    return im


EXT = {}  # name -> (ext image, (ox, oy)): the original drawing sits at (ox, oy) inside the outpainted plate


def _ext(n):
    p = ART / f"{n}-ext-hd.png"
    if not p.exists():
        return None
    off = (0, 0)
    j = ART / f"{n}-ext.json"
    if j.exists():
        off = tuple(json.loads(j.read_text())["offset"])
    return Image.open(p).convert("RGB"), off


def plate(im, grade=None, ext=None):
    """the drawing (with any mouth composited) graded; on its outpainted plate if one exists. Never padded."""
    if ext is not None:  # the outpainted plate as drawn (it contains the original; pasting the original back seams)
        im = ext[0] if im is None else im
    a = day_soft(np.asarray(im).astype(np.float32))
    if grade is not None:
        a = np.clip(a * grade, 0, 255)
    return Image.fromarray(a.round().astype(np.uint8))


PL = {}
Y8_GRADE = np.array([0.95, 0.95, 0.97], np.float32)  # QA #1: Y8 to Y4's last frame (about -6 luma, less warm)
for n in ("Y6", "Y7"):
    e = _ext(n)
    if e is not None:
        EXT[n] = e
PL["Y5"] = plate(raw("Y5"))
PL["Y6"] = plate(EXT["Y6"][0] if "Y6" in EXT else raw("Y6"))
_H7 = None
if "Y6" in EXT:
    _yy, _xx = np.mgrid[0:2560, 0:1440].astype(np.float32)
    _H7 = gaussian_filter(((((_xx - 600) / 520) ** 2 + ((_yy - 1220) / 560) ** 2) < 1).astype(np.float32), 30)[..., None]
for n in BOX:
    for i in range(4):
        if n == "Y7" and _H7 is not None:  # Y7's head on Y6-ext's plate (QA s5-v4 #1)
            big = np.asarray(EXT["Y6"][0]).astype(np.float32).copy()
            head = np.asarray(with_mouth("Y7", i)).astype(np.float32)
            big[:2560, :1440] = big[:2560, :1440] * (1 - _H7) + head * _H7
            PL[f"{n}m{i}"] = plate(Image.fromarray(big.round().astype(np.uint8)))
            continue
        PL[f"{n}m{i}"] = plate(with_mouth(n, i, None), Y8_GRADE if n == "Y8" else None)

# PV: the recents list (as the hook), the pressed Nani row, and our own calling screen, on the drawn blank screen
PV = raw("PV").resize((1440, round(raw("PV").height * 1440 / raw("PV").width)), Image.LANCZOS) \
    if raw("PV").width != 1440 else raw("PV")
PVA = day_soft(np.asarray(PV).astype(np.float32))
SCREEN = UI.find_screen(Image.fromarray(PVA.round().astype(np.uint8)), (650, 940))
_q0 = np.array(SCREEN, float)
_ux = (_q0[1] - _q0[0] + _q0[2] - _q0[3]); _ux /= np.linalg.norm(_ux)
_uy = (_q0[3] - _q0[0] + _q0[2] - _q0[1]); _uy /= np.linalg.norm(_uy)
_sx, _sy = np.array([-1, 1, 1, -1])[:, None], np.array([-1, -1, 1, 1])[:, None]
_gy = np.array([8.0, 8.0, 22.0, 22.0])[:, None]
SCREEN = [tuple(p) for p in _q0 + _sx * _ux * 19.0 + _sy * _uy * _gy]
_pv = Image.fromarray(PVA.round().astype(np.uint8))


def pressed_log(k):
    """the recents list with the Nani row pressed (k 0..1: the press highlight and a touch ripple at the row)"""
    ui = UI.call_log(highlight=0.85)
    if k > 0:
        w, h = ui.size
        cy = UI.ROW_Y["Nani"] * h
        lay = Image.new("RGBA", ui.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([14, cy - 118, w - 14, cy + 118], radius=26, fill=(255, 255, 255, int(70 * k)))
        r = 30 + 90 * k
        d.ellipse([w * 0.62 - r, cy - r, w * 0.62 + r, cy + r], fill=(255, 255, 255, int(90 * (1 - k * 0.6))))
        ui.alpha_composite(lay)
    return ui


def calling_ui(w=720, h=1560):
    import matplotlib
    fonts = Path(matplotlib.__file__).parent / "mpl-data/fonts/ttf"
    f = lambda nm, px: ImageFont.truetype(str(fonts / nm), px)  # noqa: E731
    im = Image.new("RGBA", (w, h), (14, 15, 18, 255))
    d = ImageDraw.Draw(im)
    d.text((44, 40), "8:05", font=f("DejaVuSans-Bold.ttf", 32), fill=(235, 235, 240))
    av = UI.avatar("Nani", 260)
    im.alpha_composite(av, ((w - 260) // 2, 300))
    for txt, y, font, col in (("Calling...", 610, f("DejaVuSans.ttf", 46), (170, 172, 180)),
                              ("Nani", 680, f("DejaVuSans-Bold.ttf", 84), (245, 245, 248))):
        tw = d.textlength(txt, font=font)
        d.text(((w - tw) / 2, y), txt, font=font, fill=col)
    d.ellipse([w / 2 - 70, h - 300, w / 2 + 70, h - 160], fill=(220, 55, 50))
    d.line([(w / 2 - 34, h - 222), (w / 2 + 34, h - 222)], fill=(255, 255, 255), width=12)
    return im


PL["PV0"] = UI.place(_pv, pressed_log(0.0), SCREEN)
PL["PVc"] = UI.place(_pv, calling_ui(), SCREEN)
PRESS = {i: UI.place(_pv, pressed_log(min(1.0, i / 4)), SCREEN) for i in range(1, 6)}
_q = np.array(SCREEN, float)
NANI_P = tuple((1 - UI.ROW_Y["Nani"]) * (0.5 * _q[0] + 0.5 * _q[1]) + UI.ROW_Y["Nani"] * (0.5 * _q[3] + 0.5 * _q[2]))
SC = np.mean(SCREEN, 0)

# ---------------------------------------------------------------- lip flap from the dry lines
SR = MS.SR


def states(clip, t_clip, start_closed=0.0):
    x = MS.load_clip(clip) if not isinstance(clip, np.ndarray) else clip
    n = int(np.ceil(len(x) / SR * FPS)) + 1
    w = int(SR / FPS)
    e = np.array([np.sqrt((x[i * w:(i + 1) * w + w // 2] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(n)])
    loud = np.percentile(e[e > 0], 95) if (e > 0).any() else 1.0
    r = e / max(loud, 1e-9)
    st = np.where(r < 0.12, 0, np.where(r < 0.32, 1, np.where(r < 0.62, 2, 3)))
    st[: int(round(start_closed * FPS))] = 0
    out = st.copy()  # held at least 2 frames
    i = 0
    while i < len(out):
        j = i + 1
        while j < len(out) and st[j] == st[i]:
            j += 1
        if j - i == 1 and i + 1 < len(out):
            out[i + 1] = out[i]
            i += 2
        else:
            i = j
    # a long open hold reads as a frozen mouth: inside any run of the same open state longer than 6 frames, every
    # third frame pair steps to the neighbouring open state (3 <-> 2, 2 <-> 3, 1 <-> 2)
    i = 0
    while i < len(out):
        j = i + 1
        while j < len(out) and out[j] == out[i]:
            j += 1
        if out[i] > 0 and j - i > 6:
            alt = {3: 2, 2: 3, 1: 2}[int(out[i])]
            for k in range(i + 3, j - 2, 6):
                out[k:k + 2] = alt
        i = j
    return t_clip, out


B1_CLIP = np.concatenate([MS.load_clip(MS.B1), MS.load_clip(MS.B1B)])
LIP = {"Y8": states(B1_CLIP, G["b1"], start_closed=0.5), "Y7": states(MS.B2, G["b2"])}
# QA #4: his nervous line never opens wide (state 3 -> 2; the step-variation then alternates 2 with 1)
_t, _s = LIP["Y8"]
_s = np.minimum(_s, 2)
_s = np.where((_s == 2) & (np.arange(len(_s)) % 6 >= 4), 1, _s)
LIP["Y8"] = (_t, _s)


def mouth_at(n, t):
    t0, st = LIP[n]
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(st[i]) if 0 <= i < len(st) else 0


# ---------------------------------------------------------------- camera
def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def view(im, z, cx, cy):
    sw = im.size[0]
    s0 = H_ / im.size[1]
    sc = s0 * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), sw - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    a = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (a, 0, cx - hw, 0, a, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


CX_R = 880.0  # Y6/Y7 framed 160 drawing px right and 160 down into the extensions: the hand and phone left of
Y67 = (SH["y6"], SH["end"], 1.0, 1.04)  # x 940 and above y 1500; one push across Y6 and Y7 (no reset on the cut)


def frame_at(t):
    if t < SH["pv"]:      # Y8: his line, a slow push (framed 50 px further left than v1)
        u = (t - SH["y8"]) / (SH["pv"] - SH["y8"])
        return view(PL[f"Y8m{mouth_at('Y8', t)}"], 1.0 + 0.04 * ease(u), 790, 1280)  # (clamped inside the drawing)
    if t < SH["y5"]:       # ONE phone shot: the Recents press, then "Calling... Nani" on the same framing, held
        u = (t - SH["pv"]) / (SH["y5"] - SH["pv"])
        z = 1.40 + 0.08 * ease(u)
        if t >= SH["calling"]:
            im = PL["PVc"]
        else:
            i = int(np.floor((t - TAP) * FPS))
            im = PRESS[min(5, i + 1)] if i >= 0 else PL["PV0"]
        return view(im, z, SC[0], SC[1])
    if t < SH["y6"]:       # Y5: the message at his ear
        u = (t - SH["y5"]) / (SH["y6"] - SH["y5"])
        return view(PL["Y5"], 1.0 + 0.04 * ease(u), 720, 1280)
    t0, t1, z0, z1 = Y67
    z = z0 + (z1 - z0) * (t - t0) / (t1 - t0)
    if "Y6" in EXT:  # on the outpainted plate: the hand and phone left of x 940 and above y 1500
        ox, oy = EXT["Y6"][1]
        # zoom 1.08+ and the bottom kept above y 2560: Y6's and Y7's outpainted bottom-right blanket differ
        z = z * 1.08
        return view(PL["Y6"] if t < SH["y7"] else PL[f"Y7m{mouth_at('Y7', t)}"], z, 880 + ox, 1319 + oy)
    cy = 1280.0
    CX = 720.0
    if t < SH["y7"]:       # Y6: lowered onto his chest, the stare and the cooker
        return view(PL["Y6"], z, CX, cy)
    return view(PL[f"Y7m{mouth_at('Y7', t)}"], z, CX, cy)  # Y7: turned to her on "Beta", listening, then his line


VIG = None


def finish(f, fi):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H_, 0:W].astype(np.float32)
        r2 = ((xx - W / 2) / (W / 2)) ** 2 * 0.55 + ((yy - H_ / 2) / (H_ / 2)) ** 2 * 0.45
        VIG = (1.0 - 0.12 * np.clip(r2, 0, 1.6))[..., None]
    rng = np.random.default_rng(2200_000 + fi)
    return np.clip(f * VIG + rng.normal(0, 2.6, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0 = round(CUT * FPS)
    n_end = round(END * FPS)
    if args.frames:
        d = OUT / "frames" / "s2v4"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s2-v4-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, n_end):
        ff.stdin.write(finish(frame_at(fi / FPS), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    # the mouth plan, for the strip check
    with open(OUT / "s2-v4-mouths.txt", "w") as fh:
        for fi in range(f0, n_end):
            t = fi / FPS
            n = "Y8" if t < SH["pv"] else ("Y7" if t >= SH["y7"] else None)
            if n:
                fh.write(f"{fi} {t:.3f} {n} {mouth_at(n, t)}\n")
    print("wrote", dst)


if __name__ == "__main__":
    main()
