"""S4 v2 title: the two lines of title.txt rendered ONCE with correct Devanagari shaping in headless Chrome.

PIL here has no raqm (it breaks matras and conjuncts), so each line is laid out by Chrome from an HTML page with the
OFL font file (fonts/TiroDevanagariHindi-Regular.ttf, Tiro Typeworks, Google Fonts), at 2x on a transparent page,
then reduced to 1080 x 1920. The builder only colours, blurs, fades and moves these alpha masks.

Out: work/title-l1.png, work/title-l2.png (L = coverage, 1080x1920, centred on x, line centre at the plan's y),
     work/qa/title-2x.png (both lines at 2x on a dark grey card, for the shaping check).
Plan (board/S4-PLAN.md): line 1 96 px, line 2 28 px caps tracking 0.32 em, centres y 1290 and 1382 (1368 sat 11 px under the u-matra; moved for a 25 px gap).
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
WK = HERE / "work"
FONT = HERE / "fonts" / "TiroDevanagariHindi-Regular.ttf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
L1, L2 = [s.strip() for s in (HERE / "title.txt").read_text(encoding="utf-8").splitlines() if s.strip()]
W, H = 1080, 1920
SPEC = [("l1", L1, 96, "0", 1290), ("l2", L2, 28, "0.32em", 1382)]


def render(key, text, size, track):
    html = WK / f"_title-{key}.html"
    png = WK / f"_title-{key}-2x.png"
    html.write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: T; src: url('{FONT.as_uri()}'); }}
html, body {{ margin: 0; background: transparent; width: {W}px; height: {H}px; overflow: hidden; }}
div {{ position: absolute; left: 0; width: {W}px; top: {H // 2 - size}px; line-height: {size * 2}px;
      text-align: center; font-family: T; font-size: {size}px; letter-spacing: {track}; color: #fff;
      text-rendering: geometricPrecision; -webkit-font-smoothing: antialiased; }}
</style></head><body><div>{text}</div></body></html>""", encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H}",
                    "--force-device-scale-factor=2", "--default-background-color=00000000",
                    f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
    a = np.asarray(Image.open(png).convert("RGBA"))[..., 3]
    html.unlink()
    return a, png


def main():
    big = []
    for key, text, size, track, cy in SPEC:
        a2, png = render(key, text, size, track)
        ys, xs = np.nonzero(a2 > 8)
        print(key, "2x ink box x", xs.min(), xs.max(), "y", ys.min(), ys.max())
        a1 = Image.fromarray(a2).resize((W, H), Image.LANCZOS)
        a1 = np.asarray(a1)
        # optical centre: the ink box centre (for line 1 the matras' top line and the descender-free base)
        ys, xs = np.nonzero(a1 > 8)
        dy = int(round(cy - (ys.min() + ys.max()) / 2))
        dx = int(round(W / 2 - (xs.min() + xs.max()) / 2))
        a1 = np.roll(np.roll(a1, dy, 0), dx, 1)
        ys, xs = np.nonzero(a1 > 8)
        print(key, "final box x", xs.min(), xs.max(), "(width", xs.max() - xs.min(), ") y", ys.min(), ys.max())
        Image.fromarray(a1).save(WK / f"title-{key}.png")
        big.append(np.asarray(Image.open(png).convert("RGBA"))[..., 3])
        png.unlink()
    # the 2x check card: both lines, crop around the ink
    a = np.maximum(np.roll(big[0], 2 * (1290 - H // 2), 0), np.roll(big[1], 2 * (1382 - H // 2), 0))
    ys, xs = np.nonzero(a > 8)
    a = a[ys.min() - 40: ys.max() + 40, xs.min() - 60: xs.max() + 60].astype(np.float32) / 255
    card = np.full(a.shape + (3,), 40, np.float32) * (1 - a[..., None]) + np.array([244, 239, 230]) * a[..., None]
    (WK / "qa").mkdir(exist_ok=True)
    Image.fromarray(card.astype(np.uint8)).save(WK / "qa" / "title-2x.png")


if __name__ == "__main__":
    main()
