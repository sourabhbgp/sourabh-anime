"""Reel eight hook: hd versions of every drawing layer, made the same way as the -hd keys.

Each drawing is composited at 1024x1536 over its plate (fixed versions from build/fix_layers.py when present), the whole composite goes through
Real-ESRGAN animevideov3 x4 and Lanczos to 1440x2160 (= scripts/upscale_art.sh; checked: S1-07 through this path is
bit-identical to S1-07-hd.png). The renderer pastes only the layer's own area (its alpha, upscaled) over the hd plate,
so the plate is never redrawn and the drawn part has the same texture as the keys.

Run: lab/draw-test/.venv/bin/python hook-test/build/hd_parts.py   (cached: only missing files are made)
Out: build/hook-hd/<name>.png (RGB hd composite) and <name>.a.png (hd alpha of the layer).
"""
import json, os, shutil, subprocess
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
HT = os.path.dirname(HERE)
ANIM = os.path.join(HT, 'art/anim')
FINAL = os.path.join(HT, 'art/final')
OUT = os.path.join(HERE, 'hook-hd')
TMP_IN, TMP_UP = os.path.join(OUT, '_in'), os.path.join(OUT, '_up')
ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan')
HD = (1440, 2160)

PARTS = ['catch-hands', 'catch-head', 'thumb', 'pull', 'palm', 'press', 'beta-blink', 'beta-exit',
         'mummy-eyes', 'mummy-fingers', 'mummy-smile', 'mummy-blink']
# plates without an -hd file
WORK_PLATES = {'plateA': 'work/plateA.png', 'plateB': 'work/plateB.png', 'plateD': 'work/plateD.png'}
MOUTHS = ['closed', 'slight', 'aa', 'o']
MOUTH_XY = (450, 470)          # mouths/v2: face box 450,470-650,670 of S1-07


FIXED = os.path.join(HERE, 'fixed-layers')     # build/fix_layers.py output (plates and layers) wins over art/anim


def src(path):
    rel = os.path.relpath(os.path.normpath(path), ANIM)
    f = os.path.join(FIXED, rel)
    return f if os.path.exists(f) else path


def rgba(p):
    return Image.open(src(p)).convert('RGBA')


def over(base, layer):
    b = base.convert('RGBA'); b.alpha_composite(layer); return b.convert('RGB')


def jobs():
    """name -> (composite RGB 1024, layer alpha L 1024 or None)"""
    J = {}
    for k, rel in WORK_PLATES.items():
        J['plate__' + k] = (Image.open(src(os.path.join(ANIM, rel))).convert('RGB'), None)
    for part in PARTS:
        t = json.load(open(os.path.join(ANIM, part, 'timing.json')))
        plate = Image.open(src(os.path.normpath(os.path.join(ANIM, part, t['plate'])))).convert('RGB')
        files = sorted({d['file'] for d in t['drawings']})
        for f in files:
            lay = rgba(os.path.join(ANIM, part, f))
            base = plate
            if part == 'palm' and int(f[:2]) <= 5:
                # fix_layers.py cut the clip, handset and cord out of p2..p5: plateA (handset in its clip) shows
                base = Image.open(src(os.path.join(ANIM, 'work/plateA.png'))).convert('RGB')
            J[f'{part}__{f[:-4]}'] = (over(base, lay), lay.split()[-1])
    s107 = Image.open(os.path.join(FINAL, 'S1-07.png')).convert('RGB')
    for m in MOUTHS:
        mo = rgba(os.path.join(FINAL, f'mouths/v2/mouth-{m}.png'))
        full = Image.new('RGBA', s107.size, (0, 0, 0, 0)); full.paste(mo, MOUTH_XY)
        J[f'mouth__{m}'] = (over(s107, full), full.split()[-1])
    return J


def main():
    os.makedirs(OUT, exist_ok=True)
    J = jobs()
    todo = [n for n in J if not os.path.exists(os.path.join(OUT, n + '.png'))]
    print(len(J), 'drawings,', len(todo), 'to upscale', flush=True)
    if todo:
        shutil.rmtree(TMP_IN, ignore_errors=True); shutil.rmtree(TMP_UP, ignore_errors=True)
        os.makedirs(TMP_IN); os.makedirs(TMP_UP)
        for n in todo:
            J[n][0].save(os.path.join(TMP_IN, n + '.png'))
        subprocess.run([ESR, '-i', TMP_IN, '-o', TMP_UP, '-m', os.path.expanduser('~/tools/realesrgan/models'),
                        '-n', 'realesr-animevideov3', '-s', '4', '-f', 'png'], check=True, capture_output=True)
        for n in todo:
            Image.open(os.path.join(TMP_UP, n + '.png')).convert('RGB').resize(HD, Image.LANCZOS) \
                .save(os.path.join(OUT, n + '.png'))
        shutil.rmtree(TMP_IN); shutil.rmtree(TMP_UP)
    for n, (_, a) in J.items():
        ap = os.path.join(OUT, n + '.a.png')
        if a is not None and not os.path.exists(ap):
            a.resize(HD, Image.BICUBIC).save(ap)
    print('done', flush=True)


if __name__ == '__main__':
    main()
