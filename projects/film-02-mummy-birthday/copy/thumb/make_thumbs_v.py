#!/usr/bin/env python3
"""Film 02 thumbnails, round 2 (V1..V6): T4 (the son's regret, hand in hair, the kheer) is the base of every option;
each adds T1's element (Mummy's hurt face or his shout) in a different way. Pictures: raw/V1..V5.png (codex_image.py,
prompts in raw/jobs-raw-v.json); V6 is built here from the two approved raws (raw/T4.png untouched + her eyes from
raw/T1.png as an anime cut-in panel). Words and sizes sheet reuse make_thumbs.py.

Run from the repo root:  python3 projects/film-02-mummy-birthday/copy/thumb/make_thumbs_v.py [V1 V6 ...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_thumbs import HERE, W, H, YELLOW, WHITE, cover, scrim, words, raw, sizes_sheet


def v1():  # split: her hurt (warm kitchen) | his regret (cold night), the kheer on the seam; his shout under her face
    im = scrim(cover(raw("V1.png"), W, H), (0, 480, 560, 720), 0.70, 50)
    im = words(im, [("Kya hai yaar,", WHITE, 1.0)], 20, 470, 540, max_size=140)        # above the bowl rim: may run to the seam
    return words(im, [("Mummy!", YELLOW, 1.0)], 20, 574, 384, max_size=170)              # beside the bowl


def v2():  # T4 in front, her hurt face behind him as a dim memory; his regret as the words, bottom left
    im = scrim(cover(raw("V2.png"), W, H), (0, 480, 470, 720), 0.66, 55)
    return words(im, [("Maine kya", WHITE, 1.0), ("kar diya?", YELLOW, 1.0)], 24, 488, 420, max_size=150, gap=0.12)


def v3():  # her face reflected in the steel dome he stares at
    im = scrim(cover(raw("V3b.png"), W, H), (0, 0, 600, 320), 0.55)                    # V3b = second take (true reflection)
    return words(im, [("Sorry,", WHITE, 0.86), ("Mummy...", YELLOW, 1.0)], 34, 28, 520, max_size=176, gap=0.12)


def v4():  # her small in his doorway behind him; his shout above her
    im = scrim(cover(raw("V4.png"), W, H), (0, 0, 600, 225), 0.60, 60)
    return words(im, [("Kya hai yaar,", WHITE, 1.0), ("Mummy!", YELLOW, 1.0)], 28, 22, 540, max_size=132, gap=0.11)


def v5():  # two close faces that do not look at each other, the kheer between
    im = scrim(cover(raw("V5.png"), W, H), (0, 0, 610, 200), 0.55, 60)
    return words(im, [("Mummy chup", WHITE, 1.0), ("ho gayi...", YELLOW, 1.0)], 26, 18, 560, max_size=124, gap=0.10)


def v6():  # T4's picture untouched + her hurt eyes (from T1) as an anime cut-in panel + T4's words
    im = cover(raw("T4.png"), W, H)
    eyes = raw("T1.png").crop((948, 246, 1428, 432))                      # brows, bindi, both dropped eyes
    pw, ph, sk = 548, 212, 34                                             # panel size and slant
    eyes = eyes.resize((pw + sk, round((pw + sk) * eyes.height / eyes.width)), Image.LANCZOS)
    eyes = eyes.crop((0, (eyes.height - ph) // 2, pw + sk, (eyes.height - ph) // 2 + ph))
    x0, y0 = 22, 20
    poly = [(x0 + sk, y0), (x0 + pw + sk, y0), (x0 + pw, y0 + ph), (x0, y0 + ph)]
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).polygon([(x + 6, y + 10) for x, y in poly], fill=200)
    im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, sh.filter(ImageFilter.GaussianBlur(12)))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    layer = im.copy(); layer.paste(eyes, (x0, y0)); im = Image.composite(layer, im, m)
    ImageDraw.Draw(im).line(poly + [poly[0]], fill=WHITE, width=7, joint="curve")
    im = scrim(im, (0, 250, 560, 500), 0.50, 60)
    return words(im, [("Maine kya", WHITE, 1.0), ("kar diya?", YELLOW, 1.0)], 30, 262, 520, max_size=122, gap=0.13)


MAKERS = {"V1": v1, "V2": v2, "V3": v3, "V4": v4, "V5": v5, "V6": v6}

if __name__ == "__main__":
    pick = sys.argv[1:] or list(MAKERS)
    for name in pick:
        MAKERS[name]().save(os.path.join(HERE, name + ".png"))
    have = {n: Image.open(os.path.join(HERE, n + ".png")).convert("RGB") for n in MAKERS if os.path.exists(os.path.join(HERE, n + ".png"))}
    sizes_sheet(have, "sizes-v.png")
    print("wrote", ", ".join(pick), "and sizes-v.png")
