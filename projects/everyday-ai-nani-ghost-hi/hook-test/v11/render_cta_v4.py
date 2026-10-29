"""CTA v4 (2026-10-29 next session): v3 on the new clock (cta_clock_v4.json: "Bachcho...", tighter pause, 13.4 s); writes out/cta-v4-picture.mp4.
CTA v3 (qa-full-v3b #8 #12): the bag moved in CTA1's edit, so no cross-fade: S10c sinks into the dark (0.5 s)
and CTA1 rises out of it (0.6 s) on "Nani kuch kehna" (one drawing at a time); the held card shot pushes 1.90 ->
2.14 (never still). Writes out/cta-v3-picture.mp4.
CTA v2 (Sourabh): CTA2 (her eye and the "Follow karo" card) is the MAIN frame from her line to the end: no cut to
CTA3; the pills pop in around it on her words (right of the card, clear of her eye and the card). Writes
out/cta-v2-picture.mp4. v1: S11 CTA v3 (Sourabh): no black. S10's last frame (S10c-open at its end framing) FREEZES, the push stopped, and
darkens about 40% over 1 s while the narrator speaks; on "Nani kuch kehna chahti hain" CTA1 (her one eye behind the
bag) dissolves in over 0.6 s (the edit moved the bag a little: never a hard swap); on her line CTA2 (its own closer shot on her eye and the card; her hand holds up
a torn card: "Follow karo" written on it here in Permanent Marker, perspective-matched, ink multiplied into the card);
on "share" CTA3 (her finger pointing right) and the pills SHARE, COMMENT, FOLLOW pop in one by one on her words
(the earlier reels' CTA pill: amber #F2B33D, dark #0A1020 Baloo 2 ExtraBold, uppercase; right side above her finger,
inside the safe zones; they stay to the end); her laugh; a hard cut to black at the end of the audio.
From the dissolve a very slow drift (cx 643 -> 808, z 1.12 -> 1.14) keeps her hand and finger in frame.
Clock: hook-test/v11/cta_clock.json (seconds from S11's start; filled from the approved audio).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_cta.py [--frames 1.0,6.5]
Writes out/cta-v1-picture.mp4.
"""
import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
P = H.parents[1]
ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
CK = json.loads((H / "cta_clock_v4.json").read_text())  # v4: the Bachcho line (13.4 s)
MARKER = P / "media/fonts/PermanentMarker-Regular.ttf"
BALOO = P.parents[1] / ".claude/skills/reel/templates/video/assets/fonts/baloo2-latin-800.woff2"
DARK = 0.60          # 40% darker
Z0, CX0, CY0 = 1.12, 642.9, 1182.9   # S10's last framing of S10c-open (render_s91011v3: z 1.12, (560, 1290) at (540, 1050))
Z1, CX1 = 1.14, 808.0   # the right edge of the drawing: her pointing hand whole


def rgb(n):
    a = np.asarray(Image.open(ART / f"{n}-hd.png").convert("RGB")).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


def day_soft(a):
    return np.clip(255.0 * (a / 255.0) ** 0.94 * np.array([1.02, 1.0, 0.97], np.float32), 0, 255)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def view(a, z, cx, cy):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (H_ / im.size[1]) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw, 0, k, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


# ---------------------------------------------------------------- the card: "Follow karo" in marker, on its quad
CARD = [(252, 1240), (590, 1222), (603, 1460), (265, 1480)]  # TL, TR, BR, BL in CTA2 (drawing px)


def _bil(u, v):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = CARD
    top = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
    bot = (x3 + (x2 - x3) * u, y3 + (y2 - y3) * u)
    return (top[0] + (bot[0] - top[0]) * v, top[1] + (bot[1] - top[1]) * v)


def _persp(src, dst):
    """coefficients for Image.transform(PERSPECTIVE) mapping output (dst) px to input (src) px"""
    A, b = [], []
    for (X, Y), (x, y) in zip(dst, src):
        A.append([X, Y, 1, 0, 0, 0, -x * X, -x * Y]); b.append(x)
        A.append([0, 0, 0, X, Y, 1, -y * X, -y * Y]); b.append(y)
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()


def card_ink(shape):
    tw, th = 900, 640
    t = Image.new("L", (tw, th), 0)
    d = ImageDraw.Draw(t)
    f = ImageFont.truetype(str(MARKER), 210)
    for txt, y, rot in (("Follow", 60, -2.0), ("karo", 350, 1.5)):
        layer = Image.new("L", (tw, th), 0)
        bx0, _, bx1, _ = f.getbbox(txt)
        x = (tw - (bx1 - bx0)) / 2 - bx0  # centred, the whole word inside the card
        ImageDraw.Draw(layer).text((x, y), txt, font=f, fill=255)
        t = Image.fromarray(np.maximum(np.asarray(t), np.asarray(layer.rotate(rot, resample=Image.BICUBIC, center=(tw / 2, y + 120)))))
    # a dry marker: the stroke a little uneven
    rng = np.random.default_rng(77)
    n = gaussian_filter(rng.normal(0, 1, (th, tw)), 2.5)
    a = np.asarray(t).astype(np.float32) / 255.0 * np.clip(0.88 + 0.10 * n, 0.6, 1.0)
    t = Image.fromarray((a * 255).astype(np.uint8))
    quad = [_bil(0.20, 0.10), _bil(0.95, 0.10), _bil(0.95, 0.92), _bil(0.20, 0.92)]
    co = _persp([(0, 0), (tw, 0), (tw, th), (0, th)], quad)
    m = t.transform((shape[1], shape[0]), Image.PERSPECTIVE, co, resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.7))
    return np.asarray(m).astype(np.float32)[..., None] / 255.0


INK = np.array([24.0, 18.0, 14.0], np.float32)


def with_card(a):
    m = card_ink(a.shape) * 0.9
    return a * (1 - m) + (a * INK / 255.0 * 0.5 + INK * 0.5) * m


# ---------------------------------------------------------------- the pills
def pill(text):
    f = ImageFont.truetype(str(BALOO), 84)
    x0, y0, x1, y1 = f.getbbox(text)
    tw, th = x1 - x0, y1 - y0
    pw, ph = tw + 2 * 56, 132
    im = Image.new("RGBA", (pw + 80, ph + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 52, 40 + pw, 52 + ph), radius=ph // 2, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 40, 40 + pw, 40 + ph), radius=ph // 2, fill=(242, 179, 61, 255))
    d.text((40 + (pw - tw) / 2 - x0, 40 + (ph - th) / 2 - y0), text, font=f, fill=(10, 16, 32, 255))
    return im


PILLS = [(k, pill(k.upper())) for k in ("share", "comment", "follow")]
RIGHT = 1004          # the pills' right edge in frame px (Instagram's icon column starts lower, at about y 1050)
PILL_Y = {"share": 1190, "comment": 1310, "follow": 1430}  # Sourabh: equal, visible gaps (120 px pitch, ~25 px gap)  # v4 (QA C#3/#4): smaller, higher: clear of the card and
PILL_S = 0.72                                               # of Instagram's caption zone (below y 1500)
# (her eye at about y 570, the card about y 750 to 1110; the last pill ends above y 1560, clear of the caption)


def overlay(f, t):
    im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert("RGBA")
    for k, p in PILLS:
        t0 = CK["w_" + k]
        if t < t0:
            continue
        u = min(1.0, (t - t0) / 0.36)
        s = PILL_S * (0.8 + 0.2 * (1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2))  # back.out(1.5)-like
        dy = 25 * (1 - u)  # a shorter slide: the FOLLOW pop stays above the caption zone
        q = p.resize((max(1, round(p.width * s)), max(1, round(p.height * s))), Image.LANCZOS)
        if u < 1:
            al = np.asarray(q).copy()
            al[..., 3] = (al[..., 3] * min(1.0, u / 0.5)).astype(np.uint8)
            q = Image.fromarray(al)
        x = W / 2 - q.width / 2
        y = PILL_Y[k] + dy * PILL_S - q.height / 2 + 6 * s
        im.alpha_composite(q, (int(round(x)), int(round(y))))
    return np.asarray(im.convert("RGB")).astype(np.float32)


# ---------------------------------------------------------------- plates
S10C = day_soft(rgb("S10c-open"))
C1, C3 = day_soft(rgb("CTA1")), day_soft(rgb("CTA3"))
C2 = day_soft(with_card(rgb("CTA2")))
# QA full-v4 C#1: her lips were readable and still while she speaks: they sink into the hair's shadow (a soft feathered
# ellipse over the lips only, plate px; nose, eye and chin untouched)
_yy, _xx = np.mgrid[0:C2.shape[0], 0:C2.shape[1]]
_r = np.sqrt(((_xx - 213.0) / 62.0) ** 2 + ((_yy - 1230.0) / 34.0) ** 2)
C2 = C2 * (1.0 - 0.72 * np.clip(1.6 - _r, 0.0, 1.0) ** 1.5)[..., None]


def frame_at(t):
    if t >= CK["end"]:
        return np.zeros((H_, W, 3), np.float32)
    d = 1.0 - (1.0 - DARK) * ease(t / 1.0)
    td = CK["nani_kuch"]
    v = ease((t - td) / 1.6)
    z, cx = Z0 + (Z1 - Z0) * v, CX0 + (CX1 - CX0) * v
    if t < td:  # v3: a dip: S10c sinks to near black over the 0.5 s before the word
        a = S10C * (1.0 - 0.88 * ease((t - (td - 0.5)) / 0.5))
    elif t < td + 0.6:  # CTA1 rises out of the dark
        a = C1 * (0.12 + 0.88 * ease((t - td) / 0.6))
    elif t < CK["line"]:
        a = C1
    else:  # v2: CTA2 held to the end, its own closer shot (her eye and the card), a very slow push
        u = min(max((t - CK["line"]) / max(CK["end"] - CK["line"], 0.1), 0.0), 1.0)  # linear: never a still end
        z2 = 1.90 + 0.24 * u
        sc = (H_ / C2.shape[0]) * z2
        return overlay(view(C2 * DARK, z2, 430.0 - (540 - W / 2) / sc, 1330.0 - (900 - H_ / 2) / sc), t)
    f = view(a * d, z, cx, CY0)
    return overlay(f, t)


def finish(f, i):
    rng = np.random.default_rng(1110_000 + i)
    return np.clip(f + rng.normal(0, 2.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    n = round(CK["len"] * FPS)
    if args.frames:
        d = OUT / "frames" / "cta"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            i = int(np.floor(float(ts) * FPS))
            Image.fromarray(finish(frame_at((i + 0.5) / FPS), i)).save(d / f"t{float(ts):05.2f}.png")
        return
    dst = OUT / "cta-v4-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(finish(frame_at((i + 0.5) / FPS), i).tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, n, "frames")


if __name__ == "__main__":
    main()
