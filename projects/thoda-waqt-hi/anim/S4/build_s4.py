"""Thoda Waqt S4 v1: the window time-lapse (ANIM-BRIEF-S4.md + its UPDATE, board/S4-PLAN.md, S4-CAMERA-OPINION.md).

One registered plate in five light states, crossfaded in plain sRGB, from the S3-09 corner camera; ONE constant push
1.00 to 1.20 (eased only under the two dissolves) toward (55%, 41.7%) so the window ends large and near centre; code
light layers in plate space; the title "Kuch mahine baad" screen-fixed under the window.

Clock: audio/S4/timing.json (t = 0 = centre of the S3-12 > S4 dissolve, 6.0 = centre of the dissolve into Scene 5).
The file runs t = -0.35 (tail-in) to 6.35 (handle): frame k is t = -0.35 + k / fps. Audio: audio/S4/S4-FINAL-music.wav
(it starts at t = -0.35 too).

Plates (941 x 1672, all registered to the NIGHT base, worst edge 0.94 px, work/regcheck.py):
  DAY    work/day.png            (+ the desk foreground graded 15% darker)
  DUSK   work/dusk.png
  NIGHT  board/frames/S0-window-night.png
  BLOOM  board/frames/S0-window-bloom.png (+ the desk graded 15% darker)
  NIGHT2 = NIGHT with only the glass mask changed: BLOOM's glass recoloured to NIGHT's glass (colour statistics, a rose
         trace kept) + NIGHT's own streetlight (work/night2.png, built here).
Code motion (plate space, never a moved part of the drawing):
  DAY       the sky (only where DAY shows real sky inside the glass mask) drifts right to LEFT, 14 px/s
  AFTERNOON warm grade over 0.4 s; the grille-shaped sun patch on the right wall (the grille pattern NIGHT draws there,
            gold, screen blend) climbing the wall and fading (1.10 to 1.65)
  DUSK      the streetlight comes on at 2.20 (3-frame flicker, then steady), a glow sprite in the glass mask
  NIGHT     the sky deepens a little (glass mask grade)
  MORNING   the sun warms and brightens a little across the state
  NIGHT 2   the last blue deepens (glass mask grade)

Run (.venv-parler): python build_s4.py [--fps 30] [--still T] [--prep] [--join]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FR = PROJ / "board" / "frames"
WK = HERE / "work"


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


W, H = 1080, 1920
RFPS = int(arg("--fps", 24))
OUT = HERE / ("S4-v1.mp4" if RFPS == 24 else f"S4-v1-{RFPS}fps.mp4")
AUDIO = PROJ / "audio/S4/S4-FINAL-music.wav"
TJ = json.load(open(PROJ / "audio/S4/timing.json"))
T0, T1 = TJ["file"]["starts_at_t"], TJ["file"]["ends_at_t"]       # -0.35, 6.35
DIS = 0.7
PW, PH = 941, 1672

# ================================================================ plates and masks
def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


GLASS = np.asarray(Image.open(WK / "glass-mask.png").convert("L"), np.float32)[..., None] / 255.0


def smoothstep(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def poly_mask(pts, blur):
    m = Image.new("L", (PW, PH), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), np.float32)[..., None] / 255.0


# the desk foreground (desk top, lamp, pen cup, bottle, glass, laptop, books, headphones, the chair): graded 15% darker
# in DAY and MORNING so the window is always the brightest thing (a grade, no warp)
DESK = poly_mask([(0, 860), (250, 860), (260, 1130), (330, 1120), (420, 1235), (470, 1290), (760, 1500), (760, 1672),
                  (0, 1672)], 30)
# the right wall where the afternoon sun patch may fall (window frame and headboard excluded, the print included)
WALL = poly_mask([(662, 300), (941, 300), (941, 848), (668, 850)], 3)


def sky_mask(day):
    """Real sky inside the glass in DAY: blue-ish and bright, not leaves or grille."""
    r, g, b = day[..., 0], day[..., 1], day[..., 2]
    m = ((b > r + 18) & (b > 150) & (g > 120)).astype(np.float32)
    m = nd.binary_opening(m > 0.5, iterations=1).astype(np.float32)
    m = nd.binary_erosion(m > 0.5, iterations=1).astype(np.float32)
    m = nd.gaussian_filter(m, 0.8)[..., None]
    return m * GLASS


def sky_fill(day, m):
    """The DAY sky with the non-sky pixels of the panes filled by the surrounding sky (normalised convolution), so the
    sky texture can drift behind the leaves and the grille."""
    w = (m[..., 0] > 0.5).astype(np.float32)
    out = day.copy()
    for s in (3, 8, 20, 50):
        num = nd.gaussian_filter(out * w[..., None], (s, s, 0))
        den = nd.gaussian_filter(w, s)[..., None]
        fill = num / np.maximum(den, 1e-4)
        hole = (w < 0.5)[..., None] & (den > 0.05)
        out = np.where(hole, fill, out)
        w = np.maximum(w, (den[..., 0] > 0.05).astype(np.float32))
    return out


def wall_pattern(night):
    """The grille pattern NIGHT draws on the right wall (the streetlight through the grille), as a 0..1 mask."""
    lum = night.mean(2)
    hi = lum - nd.gaussian_filter(lum, 22)
    m = np.clip((hi - 4) / 14, 0, 1)
    reg = np.zeros_like(m)
    reg[600:850, 700:941] = 1
    reg[470:725, 728:895] = 0              # not the print's own drawing
    m = nd.gaussian_filter(m * nd.gaussian_filter(reg, 6), 2.0)
    return m / max(m.max(), 1e-6)


def night2_plate(night, bloom):
    """NIGHT with only the glass changed: BLOOM's glass in night colours (mean/std transfer to NIGHT's glass, a trace
    of rose kept), a touch lighter than 1 am, + NIGHT's own streetlight."""
    g = GLASS[..., 0] > 0.5
    src, ref = bloom[g], night[g]
    out = (bloom - src.mean(0)) / (src.std(0) + 1e-6) * ref.std(0) * 0.9 + ref.mean(0) * 1.06
    rose = bloom * np.array([0.42, 0.24, 0.34], np.float32)              # dark rose
    lum_b = bloom.mean(2, keepdims=True)
    pink = np.clip((bloom[..., :1] - bloom[..., 1:2]) / 60.0, 0, 1)      # the blossoms (red over green)
    out = (out * (1 - 0.45 * pink) + rose * 0.45 * pink) * (1 - 0.38 * pink)
    # the streetlight: NIGHT's bright lamp and its halo (where NIGHT's glass is far brighter than its surround)
    nl = night.mean(2)
    lamp = np.clip((nl - nd.gaussian_filter(nl, 30) - 25) / 60, 0, 1)
    lamp = nd.gaussian_filter(lamp * (np.hypot(*np.mgrid[0:PH, 0:PW] - np.array([496, 526])[:, None, None]) < 70), 1)
    out = out * (1 - lamp[..., None]) + night * lamp[..., None]
    out = np.clip(out, 0, 255)
    return night * (1 - GLASS) + out * GLASS


LAMP = (526.0, 496.0)   # the streetlight in the glass (NIGHT's brightest glass pixel)


def prep():
    night = load(FR / "S0-window-night.png")
    day = load(WK / "day.png")
    dusk = load(WK / "dusk.png")
    bloom = load(FR / "S0-window-bloom.png")
    n2 = night2_plate(night, bloom)
    Image.fromarray(np.clip(n2 + 0.5, 0, 255).astype(np.uint8)).save(WK / "night2.png")
    sm = sky_mask(day)
    P = dict(DAY=day * (1 - 0.15 * DESK), DUSK=dusk, NIGHT=night, BLOOM=bloom * (1 - 0.15 * DESK), NIGHT2=n2)
    return P, dict(sky=sm, skyfill=sky_fill(day * (1 - 0.15 * DESK), sm), wallpat=wall_pattern(night))


P, M = prep()
YY, XX = np.mgrid[0:PH, 0:PW].astype(np.float32)
LAMP_D = np.hypot(XX - LAMP[0], YY - LAMP[1])

# ================================================================ the states (S4-PLAN.md table)
XF = [("DAY", "DUSK", 1.50, 1.85), ("DUSK", "NIGHT", 2.35, 2.65), ("NIGHT", "BLOOM", 3.15, 3.45),
      ("BLOOM", "NIGHT2", 4.45, 4.75)]


def weights(t):
    w = {"DAY": 1.0}
    for a, b, s, e in XF:
        k = ease((t - s) / (e - s))
        if k > 0:
            w = {n: v * (1 - k) for n, v in w.items()}
            w[b] = w.get(b, 0.0) + k
    return {n: v for n, v in w.items() if v > 1e-4}


def grade(img, mul):
    return img * np.asarray(mul, np.float32)


def layer(name, t):
    im = P[name].copy()
    if name == "DAY":
        # clouds: the real sky drifts right to left, behind the leaves and the grille
        dx = -14.0 * (t - T0)
        sh = nd.shift(M["skyfill"], (0, dx, 0), order=1, mode="nearest")
        im = im * (1 - M["sky"]) + sh * M["sky"]
        # the afternoon: warm grade over 0.4 s (1.05 to 1.45)
        k = ease((t - 1.05) / 0.40)
        if k > 0:
            im = grade(im, [1 + 0.07 * k, 1 + 0.005 * k, 1 - 0.13 * k])
        # the sun patch: the grille pattern on the right wall, gold to deep orange, climbing past the print and
        # stretching taller; up 1.10 to 1.25, down 1.45 to 1.65
        a = ease((t - 1.10) / 0.15) * (1 - ease((t - 1.45) / 0.20))
        if a > 0:
            u = min(1.0, max(0.0, (t - 1.10) / 0.55))
            dy = 60 - 330 * u                                  # starts low on the wall, climbs past the print
            sy = 1.0 + 0.35 * u                                # stretching taller as the sun sinks
            cy = 740.0
            pat = nd.affine_transform(M["wallpat"], [1 / sy, 1.0], offset=[cy - (cy + dy) / sy, 0.0], order=1,
                                      mode="constant")
            pat = nd.gaussian_filter(pat, 2.5)[..., None] * WALL
            col = np.array([255, 205, 120], np.float32) * (1 - u) + np.array([255, 150, 70], np.float32) * u
            light = pat * a * 0.55
            im = 255 - (255 - im) * (1 - light * col / 255)          # screen
    elif name == "DUSK":
        # the streetlight comes on at 2.20: on, off, on (3 frames), then steady
        if t >= 2.20:
            f = (t - 2.20) * 24
            on = 0.0 if 1.0 <= f < 2.0 else (0.6 if f < 1.0 else min(1.0, 0.8 + 0.2 * (f - 2.0)))
            core = np.clip(1 - LAMP_D / 9.0, 0, 1) ** 1.5
            halo = np.exp(-(LAMP_D / 34.0) ** 2) * 0.55 + np.exp(-(LAMP_D / 90.0) ** 2) * 0.18
            g = (core + halo)[..., None] * GLASS * on
            col = np.array([225, 235, 255], np.float32)
            im = 255 - (255 - im) * (1 - g * col / 255)
    elif name == "NIGHT":
        k = min(1.0, max(0.0, (t - 2.65) / 0.5))
        im = im * (1 - GLASS) + grade(im, [1 - 0.10 * k, 1 - 0.10 * k, 1 - 0.06 * k]) * GLASS
    elif name == "BLOOM":
        k = min(1.0, max(0.0, (t - 3.30) / 1.30))
        im = grade(im, [1 + 0.05 * k, 1 + 0.03 * k, 1 + 0.0 * k])
    elif name == "NIGHT2":
        k = min(1.0, max(0.0, (t - 4.75) / 0.90))
        im = im * (1 - GLASS) + grade(im, [1 - 0.10 * k, 1 - 0.09 * k, 1 - 0.05 * k]) * GLASS
    return im


def plate_at(t):
    out = None
    for n, k in weights(t).items():
        x = layer(n, t) * k
        out = x if out is None else out + x
    return np.clip(out, 0, 255)


# ================================================================ the camera: one push 1.00 to 1.20
Z0, Z1 = 1.00, 1.20
C0, C1 = (50.0, 50.0), (55.0, 100 / Z1 / 2)          # end centre (55, 41.67): the top edge of the plate holds


def u_of(t):
    """Trapezoid velocity: eases in under the in-dissolve (-0.35 to 0.35), constant, eases out under the out-dissolve
    (5.65 to 6.35). Normalised 0..1 over the file."""
    a, b, r = T0, T1, DIS
    vmax = 1.0 / ((b - a) - r)
    t = min(b, max(a, t))
    if t < a + r:
        return 0.5 * vmax * (t - a) ** 2 / r
    if t > b - r:
        return 1.0 - 0.5 * vmax * (b - t) ** 2 / r
    return vmax * (r / 2 + (t - a - r))


def box_at(t):
    u = u_of(t)
    z = Z0 * (Z1 / Z0) ** u
    w = 100.0 / z
    cx = C0[0] + (C1[0] - C0[0]) * u
    cy = C0[1] + (C1[1] - C0[1]) * u
    x0 = min(max(cx - w / 2, 0.0), 100 - w)
    y0 = min(max(cy - w / 2, 0.0), 100 - w)
    return x0, y0, w, z


BW, BH = PH * 9 / 16, PH                               # the plate's 9:16 area (940.5 x 1672, centred)
OX = (PW - BW) / 2


def crop(img, t):
    x0, y0, w, _ = box_at(t)
    im = Image.fromarray(np.clip(img + 0.5, 0, 255).astype(np.uint8))
    X0, Y0 = OX + BW * x0 / 100, BH * y0 / 100
    return im.resize((W, H), Image.LANCZOS, box=(X0, Y0, X0 + BW * w / 100, Y0 + BH * w / 100))


# ================================================================ the title
FONT = ImageFont.truetype(str(HERE / "fonts" / "Baloo2-wght.ttf"), 64)
FONT.set_variation_by_axes([700])
TEXT = "Kuch mahine baad"
TEXT_CY = 1300                                          # screen-fixed, just under the window (68% down)


def text_layer():
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    l, tp, r, b = d.textbbox((0, 0), TEXT, font=FONT)
    x = (W - (r - l)) / 2 - l
    y = TEXT_CY - (b + tp) / 2
    fill = Image.new("L", (W, H), 0)
    ImageDraw.Draw(fill).text((x, y), TEXT, font=FONT, fill=255)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).text((x, y + 2), TEXT, font=FONT, fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(5))         # ~10 px soft shadow
    return np.asarray(fill, np.float32) / 255, np.asarray(sh, np.float32) / 255


TXT, TSH = text_layer()
TCOL = np.array([0xF4, 0xEF, 0xE6], np.float32)


def text_alpha(t):
    a = ease((t - 3.50) / 0.30) * (1 - ease((t - 5.65) / 0.40))
    rise = 10 * (1 - ease((t - 3.50) / 0.30))
    return a, rise


def add_text(fr, t):
    a, rise = text_alpha(t)
    if a <= 1e-3:
        return fr
    s = int(round(rise))
    txt = np.roll(TXT, s, 0)
    tsh = np.roll(TSH, s, 0)
    x = fr.astype(np.float32)
    x = x * (1 - (0.45 * a) * tsh[..., None])
    al = (0.92 * a) * txt[..., None]
    x = x * (1 - al) + TCOL * al
    return x


def frame(t):
    im = np.asarray(crop(plate_at(t), t), np.float32)
    return np.clip(add_text(im, t) + 0.5, 0, 255).astype(np.uint8)


# ================================================================ output
def encode(frames_iter, out, audio=AUDIO, fps=None):
    fps = fps or RFPS
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
         "-i", "-", "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)],
        stdin=subprocess.PIPE)
    n = 0
    for im in frames_iter:
        enc.stdin.write(im.tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    print("frames", n, "->", out)


def nframes(fps):
    return int(math.floor((T1 - T0) * fps + 1e-6)) + 1


def write_json():
    rows = [dict(t=round(T0 + k / 24, 4), u=round(u_of(T0 + k / 24), 4), box=[round(v, 3) for v in box_at(T0 + k / 24)])
            for k in range(0, nframes(24), 12)]
    json.dump(dict(scene="Thoda Waqt S4 v1", fps=24, file=[T0, T1], states=TJ["states"], crossfades=XF,
                   camera=dict(zoom=[Z0, Z1], centre_start=C0, centre_end=[C1[0], round(C1[1], 2)],
                               profile="trapezoid velocity, eased under both dissolves (0.7 s)", samples=rows),
                   text=dict(words=TEXT, font="Baloo 2 700 64 px", colour="#F4EFE6 92%", centre_y=TEXT_CY,
                             timing=TJ["text"]),
                   desk_grade="-15% in DAY and BLOOM", audio=str(AUDIO.relative_to(PROJ))),
              open(HERE / "timing-s4-v1.json", "w"), indent=1)


# ================================================================ the join preview: S3 v4's last 3 s > S4 v1
def s3_tail_frames():
    """S3-12 as Scene 3 v4 renders it (its builder with --v4: v5 layers off, the faces patch on), for S3 t past 45.6
    (the plate is at the full frame there: S3's pull-back cannot continue past the full plate, so it rests; its own
    layers keep moving)."""
    sys.argv += ["--v4"]
    sys.path.insert(0, str(PROJ / "anim" / "S3"))
    import importlib
    b = importlib.import_module("build_slideshow_v5")
    s = b.SHOTS[-1]

    def f(t3):
        box = b.box_at(s, min(t3, b.SCENE_END - 1e-6))
        return np.clip(b.render_shot(s, t3) + 0.5, 0, 255).astype(np.uint8)
    return b, f


def join():
    v4 = PROJ / "anim/S3/S3-slideshow-v4.mp4"
    S3_END = 45.6
    n_pre = round(2.65 * 24)                             # S3 v4 frames before the dissolve (to 45.25)
    j0 = (S3_END - 0.35) - n_pre / 24                    # 42.583: on S3's 24 fps frame grid
    n_dis = round(DIS * 24)                              # 16.8 -> 17 frames: 45.25 .. 45.95
    n_all = n_pre + round((T1 - T0) * 24)                # then S4 to its end
    b, s3f = s3_tail_frames()
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{j0:.4f}", "-i", str(v4), "-frames:v",
                            str(round(0.35 * 24) + n_pre + 1), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    v4f = [np.frombuffer(dec.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3)
           for _ in range(n_pre + round(0.35 * 24))]
    dec.stdout.close()

    def frames():
        for n in range(n_all):
            tj = j0 + n / 24                             # S3 clock
            t4 = tj - S3_END                             # S4 clock
            if tj < S3_END - 0.35:
                yield v4f[n]
                continue
            k = ease((t4 + 0.35) / DIS)                  # S4's share
            if k >= 1 - 1e-4:
                yield frame(t4)
                continue
            a = v4f[n].astype(np.float32) if (n < len(v4f) and tj < S3_END) else s3f(tj).astype(np.float32)
            yield np.clip(a * (1 - k) + frame(t4).astype(np.float32) * k + 0.5, 0, 255).astype(np.uint8)

    wav = WK / "_join.wav"
    s3a = PROJ / "audio/S3/S3-FINAL-music.wav"
    # S3 to 45.25, S4's file from 45.25 (same signal under the first 0.2 s: equal-gain crossfade)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{j0:.5f}", "-t", f"{2.65 + 0.2:.3f}", "-i", str(s3a), "-i", str(AUDIO),
                    "-filter_complex",
                    f"[0:a]afade=t=out:st={n_pre / 24:.5f}:d=0.2:curve=tri[a];[1:a]afade=t=in:st=0:d=0.2:curve=tri,"
                    f"adelay={n_pre / 24 * 1000:.2f}|{n_pre / 24 * 1000:.2f}[b];[a][b]amix=inputs=2:normalize=0", "-c:a", "pcm_s24le", str(wav)], check=True)
    encode(frames(), HERE / "S3S4-join.mp4", audio=wav, fps=24)
    wav.unlink()


def main():
    write_json()
    if "--prep" in sys.argv:
        return
    if "--still" in sys.argv:
        t = float(arg("--still", 0))
        Image.fromarray(frame(t)).save(WK / "qa" / f"still_{t:.2f}.png")
        return
    if "--join" in sys.argv:
        join()
        return
    n = nframes(RFPS)
    encode((frame(T0 + k / RFPS) for k in range(n)), OUT)


if __name__ == "__main__":
    main()
