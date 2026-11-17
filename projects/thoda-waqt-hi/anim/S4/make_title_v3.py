"""S4 v3 title: three designs (A, B, C) as stills on the bloom frame (ANIM-BRIEF-S4-V3-TITLE.md step 1).

Each design is laid out ONCE by headless Chrome (correct Devanagari shaping; PIL here has no raqm) from an HTML page
with OFL font files, at 2x on a transparent page, one layer per pass (line 1, line 2, ornament: the others hidden, the
layout identical), reduced to 1080 x 1920 alpha masks: work/title-v3-<D>-l1.png / -l2.png / -orn.png. The look
(scrim, shadow, glow, colour) is done here in numpy, the same way the builder will animate it.
The words come from title.txt (UTF-8); nothing is typed in the terminal.

Out: work/title-A.png, -B.png, -C.png (1080x1920 on the bloom frame), work/title-options.jpg (side by side),
     work/qa-v2/title-v3-<D>-2x.png (the shaping check at 2x).
Run (.venv-parler): python make_title_v3.py
"""
import subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
WK = HERE / "work"
FD = HERE / "fonts"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
L1, L2 = [s.strip() for s in (HERE / "title.txt").read_text(encoding="utf-8").splitlines() if s.strip()]
W, H = 1080, 1920
MAXW = 940                                     # 70 px sides at most (Instagram's 60 px + a margin)
CY = 960                                       # the block's centre: the centre of the picture

# ------------------------------------------------------------------ the three designs
D = {
    # A: the literary book title, made strong. Tiro (calligraphic book serif) thickened with a fine stroke; a thin rule
    #    with a small diamond between the lines; the English in Tiro's own caps; a deep oval shade behind the centre.
    "A": dict(font="TiroDevanagariHindi-Regular.ttf", w1=400, s1=170, w2=400, r2=0.45, track2="0.14em", gap=30,
              stroke=(1.4, 0.7), stretch=100, orn="diamond", ornw=190, col=(246, 241, 232), op=(1.0, 0.97),
              scrim=dict(kind="oval", rx=660, ry=360, k=0.52, p=1.3), dim=0.08,
              shadow=(0.60, 9), glow=((255, 236, 205), 14, 0.22), name="A  Tiro + stroke, rule and diamond, oval shade"),
    # B: the authoritative film title. Eczar Bold (a strong display Devanagari with sharp terminals); one plain rule
    #    between the lines; a wide cinematic band of shade across the centre; a warm gold glow.
    "B": dict(font="Eczar-wght.ttf", w1=700, s1=170, w2=600, r2=0.45, track2="0.16em", gap=30,
              stroke=(0, 0), stretch=100, orn="rule", ornw=300, col=(255, 247, 234), op=(1.0, 0.97),
              scrim=dict(kind="band", hh=330, k=0.55, p=1.4), dim=0.10,
              shadow=(0.55, 10), glow=((255, 190, 110), 24, 0.38), name="B  Eczar Bold, one rule, band shade, gold glow"),
    # C: the poster title. Noto Serif Devanagari Bold, condensed (width 80%) so it can be the biggest; three small
    #    dots between the lines; the whole frame dims and the centre more; a soft white glow, the letters give light.
    "C": dict(font="NotoSerifDevanagari-wdth-wght.ttf", w1=700, s1=190, w2=600, r2=0.45, track2="0.08em", gap=36,
              stroke=(0, 0), stretch=80, orn="dots", ornw=0, col=(252, 248, 242), op=(1.0, 0.97),
              scrim=dict(kind="oval", rx=760, ry=440, k=0.42, p=1.1), dim=0.18,
              shadow=(0.45, 12), glow=((255, 250, 240), 18, 0.50), name="C  Noto Serif Bold condensed, three dots, frame dim, white glow"),
    # B2: Sourabh's pick, the director's TONED-DOWN B (board/S4-TITLE-OPINION.md): smaller and lighter line 1, lower
    #     (CY 1010) so the top two thirds of the window stay clean, the English kept large, a warm white glow, a
    #     lighter band and dim. The bloom reads first, the title second.
    "B2": dict(font="Eczar-wght.ttf", w1=600, s1=125, w2=600, r2=0.48, track2="0.16em", gap=30, cy=1010,
               stroke=(0, 0), stretch=100, orn="rule", ornw=220, col=(255, 247, 234), op=(1.0, 0.97),
               scrim=dict(kind="band", hh=260, k=0.30, p=1.4), dim=0.04,
               shadow=(0.55, 10), glow=((255, 225, 190), 16, 0.15), name="B2  toned-down B (director)"),
}
RW = 1800                                      # the render page is wider than the frame so nothing is clipped


def html(spec, s1, layer):
    f = (FD / spec["font"]).as_uri()
    s2 = round(s1 * spec["r2"])
    vis = {k: ("visible" if k == layer else "hidden") for k in ("l1", "l2", "orn")}
    o = spec["orn"]
    if o == "diamond":
        orn = (f'<div class="orn" style="visibility:{vis["orn"]}"><i class="rule"></i><i class="dia"></i>'
               f'<i class="rule"></i></div>')
    elif o == "rule":
        orn = f'<div class="orn" style="visibility:{vis["orn"]}"><i class="rule"></i></div>'
    elif o == "dots":
        orn = f'<div class="orn" style="visibility:{vis["orn"]}"><i class="dot"></i><i class="dot"></i><i class="dot"></i></div>'
    else:
        orn = ""
    l2 = f'<div class="l2" style="visibility:{vis["l2"]}">{L2}</div>'
    if o == "flank":                      # the rules sit on the English line's sides (ornament layer only)
        l2 = (f'<div class="row"><i class="rule" style="visibility:{vis["orn"]}"></i>{l2}'
              f'<i class="rule" style="visibility:{vis["orn"]}"></i></div>')
    rule_w = spec["ornw"] * s1 / 150
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: T; src: url('{f}'); }}
html, body {{ margin: 0; background: transparent; width: {RW}px; height: {H}px; overflow: hidden; }}
.blk {{ position: absolute; left: 0; width: {RW}px; top: {spec.get('cy', CY)}px; transform: translateY(-50%);
       display: flex; flex-direction: column; align-items: center; font-family: T; color: #fff;
       text-rendering: geometricPrecision; -webkit-font-smoothing: antialiased; }}
.l1 {{ font-size: {s1}px; font-weight: {spec['w1']}; line-height: 1.25; white-space: nowrap;
       font-stretch: {spec['stretch']}%; -webkit-text-stroke: {spec['stroke'][0]}px #fff; }}
.l2 {{ font-size: {s2}px; font-weight: {spec['w2']}; letter-spacing: {spec['track2']}; line-height: 1.2;
      white-space: nowrap; margin-right: -{spec['track2']}; font-stretch: 100%; -webkit-text-stroke: {spec['stroke'][1]}px #fff; }}
.orn {{ display: flex; align-items: center; gap: {round(s1 * 0.07)}px; height: {round(s1 * 0.30)}px; margin: 0 0 {round(s1 * 0.06)}px 0; }}
.row {{ display: flex; align-items: center; gap: {round(s2 * 0.6)}px; }}
.rule {{ display: block; width: {rule_w:.0f}px; height: {max(2, round(s1 * 0.018))}px; background: #fff; }}
.dia {{ display: block; width: {s1 * 0.085:.0f}px; height: {s1 * 0.085:.0f}px; background: #fff; transform: rotate(45deg); }}
.dot {{ display: block; width: {s1 * 0.05:.0f}px; height: {s1 * 0.05:.0f}px; border-radius: 50%; background: #fff; }}
</style></head><body><div class="blk"><div class="l1" style="visibility:{vis['l1']}">{L1}</div>{orn}
<div style="height:{0 if o in ('diamond', 'dots', 'rule') else spec['gap']}px"></div>{l2}</div></body></html>"""


def shoot(page, key):
    p = WK / f"_t3-{key}.html"
    png = WK / f"_t3-{key}.png"
    p.write_text(page, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={RW},{H}",
                    "--force-device-scale-factor=2", "--default-background-color=00000000", f"--screenshot={png}",
                    p.as_uri()], check=True, capture_output=True)
    a2 = np.asarray(Image.open(png).convert("RGBA"))[..., 3].copy()
    p.unlink()
    png.unlink()
    return a2


def ink(a, thr=8):
    ys, xs = np.nonzero(a > thr)
    return xs.min(), xs.max(), ys.min(), ys.max()


def layers(key, spec):
    s1 = spec["s1"]
    for _ in range(3):                      # fit the block inside MAXW (both lines scale together)
        a2 = {k: shoot(html(spec, s1, k), f"{key}{k}") for k in ("l1", "l2", "orn")}
        allx = np.maximum.reduce([a2[k] for k in a2])
        x0, x1, y0, y1 = ink(allx)
        wpx = (x1 - x0) / 2
        if wpx <= MAXW:
            break
        s1 = s1 * MAXW / wpx * 0.995
    spec["s1_used"] = round(s1, 1)
    # 2x shaping check card
    x0, x1, y0, y1 = ink(allx)
    crop = allx[y0 - 40:y1 + 40, x0 - 60:x1 + 60].astype(np.float32) / 255
    card = np.full(crop.shape + (3,), 36, np.float32) * (1 - crop[..., None]) + np.array([244, 239, 230]) * crop[..., None]
    Image.fromarray(card.astype(np.uint8)).save(WK / "qa-v2" / f"title-v3-{key}-2x.png")
    out = {}
    off = (RW - W)  # 2x px: (RW - W) / 2 at 1x
    for k, a in a2.items():
        a = a[:, off: off + 2 * W]
        a1 = np.asarray(Image.fromarray(a).resize((W, H), Image.LANCZOS), np.float32) / 255
        Image.fromarray((a1 * 255 + 0.5).astype(np.uint8)).save(WK / f"title-v3-{key}-{k}.png")
        out[k] = a1
    allm = np.maximum.reduce(list(out.values()))
    bx = ink((allm * 255).astype(np.uint8))
    l1b, l2b = ink((out["l1"] * 255).astype(np.uint8)), ink((out["l2"] * 255).astype(np.uint8))
    spec["boxes"] = dict(block=bx, l1=l1b, l2=l2b)
    return out


# ------------------------------------------------------------------ the look (numpy, as the builder will animate it)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def look(base, L, spec, k=1.0):
    x = base.astype(np.float32)
    if spec["dim"]:
        x = x * (1 - spec["dim"] * k)
    sc = spec["scrim"]
    if sc["kind"] == "oval":
        r = np.hypot((XX - W / 2) / sc["rx"], (YY - spec.get("cy", CY)) / sc["ry"])
        m = np.clip(1 - r, 0, 1) ** sc["p"]
    else:
        m = np.clip(1 - np.abs(YY - spec.get("cy", CY)) / sc["hh"], 0, 1) ** sc["p"]
        m = m * (0.75 + 0.25 * np.clip(1 - np.abs(XX - W / 2) / (W * 0.9), 0, 1))
    m = nd.gaussian_filter(m, 20)
    x = x * (1 - sc["k"] * k * m)[..., None]
    allm = np.maximum.reduce([L["l1"] * spec["op"][0], L["l2"] * spec["op"][1], L["orn"] * spec["op"][1]])
    so, sb = spec["shadow"]
    sh = nd.gaussian_filter(nd.shift(allm, (3, 0), order=1), sb) * so + nd.gaussian_filter(allm, sb * 2.5) * so * 0.4
    x = x * (1 - np.clip(sh, 0, 1) * k)[..., None]
    if spec["glow"]:
        gc, gr, gk = spec["glow"]
        g = nd.gaussian_filter(allm, gr) * gk * k
        x = 255 - (255 - x) * (1 - g[..., None] * np.array(gc, np.float32) / 255)
    col = np.array(spec["col"], np.float32)
    a = (allm * k)[..., None]
    x = x * (1 - a) + col * a
    return np.clip(x + 0.5, 0, 255).astype(np.uint8)


def bloom_frame(t=6.0):
    p = WK / f"bloom-frame-{t:.2f}.png"
    if not p.exists():
        sys.argv = [sys.argv[0]]
        sys.path.insert(0, str(HERE))
        import build_s4_v2 as B
        im = np.asarray(B.crop(B.plate_at(t), t), np.uint8)
        Image.fromarray(im).save(p)
    return np.asarray(Image.open(p).convert("RGB"))


def main():
    base = bloom_frame(6.0)
    keys = sys.argv[1:] or list(D)
    outs = []
    for key in keys:
        spec = D[key]
        L = layers(key, spec)
        im = Image.fromarray(look(base, L, spec))
        im.save(WK / f"title-{key}.png")
        outs.append(im)
        b = spec["boxes"]
        print(key, "s1", spec["s1_used"], "s2", round(spec["s1_used"] * spec["r2"], 1), "block", b["block"],
              "l1 w", b["l1"][1] - b["l1"][0], "l2 w", b["l2"][1] - b["l2"][0])
    if keys != ["A", "B", "C"]:
        return
    # side by side, labelled under each (Latin only)
    sw, shh = 540, 960
    sheet = Image.new("RGB", (sw * 3 + 40, shh + 60), (24, 24, 24))
    d = ImageDraw.Draw(sheet)
    for i, (im, (key, spec)) in enumerate(zip(outs, D.items())):
        sheet.paste(im.resize((sw, shh), Image.LANCZOS), (i * (sw + 20), 0))
        d.text((i * (sw + 20) + 10, shh + 18), spec["name"], fill=(230, 230, 230))
    sheet.save(WK / "title-options.jpg", quality=90)


if __name__ == "__main__":
    main()
