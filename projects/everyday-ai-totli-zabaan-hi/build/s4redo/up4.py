"""Real-ESRGAN x2 (realesr-animevideov3-x2) of the plates the tight face crops use, and of their patches.
A patch is never upscaled alone: it is laid on its plate, a crop of that composite (patch box + 24 px) is upscaled, then the box is cut
back out with the patch alpha resized x2, so pixels under a toggling patch match the upscaled plate (no shimmer).
Out: up4/<plate>.png, up4/<patch>.png (RGBA), up4/boxes.json (plate px of the x2 plate). Run with the sandbox off (Vulkan)."""
import json, os, subprocess, sys, shutil
import numpy as np
from PIL import Image
import e6port as E
OUT = E.HERE + '/up4'; TMP = OUT + '/tmp'
ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
FAM = {'M-medium': ['head4', 'head5', 'head6', 'head8', 'head9'] + [f'turn56-{k}' for k in range(1, 8)] + [f'turn89-{k}' for k in range(1, 6)] + ['hand5', 'hand6', 'fist'],
       'S13a': ['s13b', 'lips-full'],
       'N4-PEAK-dry': ['k-press', 'k-aa', 'k-ee', 'k-half', 'k-ta', 'k-blink', 'k-blink-wet', 'k-squeeze-wet'] + [f'k-tear{k}' for k in range(1, 9)]}
def esr(src_dir, dst_dir):
    os.makedirs(dst_dir, exist_ok=True)
    subprocess.run([ESR, '-i', src_dir, '-o', dst_dir, '-n', 'realesr-animevideov3-x2', '-s', '2', '-m', MOD, '-f', 'png'], check=True, capture_output=True)
def prep_patch(plate, rgba, box, name, M=24):
    """plate float RGB (x1 px), rgba patch, box (x, y) plate px: writes the composite crop, returns its meta"""
    a = rgba[..., 3]; ys, xs = np.nonzero(a > 0)
    bx, by = box; x0, x1, y0, y1 = bx + xs.min(), bx + xs.max() + 1, by + ys.min(), by + ys.max() + 1
    X0, Y0, X1, Y1 = max(x0 - M, 0), max(y0 - M, 0), min(x1 + M, plate.shape[1]), min(y1 + M, plate.shape[0])
    reg = plate[Y0:Y1, X0:X1].copy(); h, w = rgba.shape[:2]
    px0, py0 = max(bx, X0), max(by, Y0); px1, py1 = min(bx + w, X1), min(by + h, Y1)
    sub = rgba[py0 - by:py1 - by, px0 - bx:px1 - bx].astype(np.float32); al = sub[..., 3:] / 255
    reg[py0 - Y0:py1 - Y0, px0 - X0:px1 - X0] = reg[py0 - Y0:py1 - Y0, px0 - X0:px1 - X0] * (1 - al) + sub[..., :3] * al
    Image.fromarray(np.clip(reg + .5, 0, 255).astype(np.uint8)).save(f'{TMP}/in/{name}.png')
    return dict(crop=(X0, Y0, X1, Y1), cut=(x0, y0, x1, y1), box=(bx, by))
def finish_patch(rgba, meta, name):
    up = np.asarray(Image.open(f'{TMP}/out/{name}.png').convert('RGB'))
    X0, Y0, X1, Y1 = meta['crop']; x0, y0, x1, y1 = meta['cut']; bx, by = meta['box']
    rgb = up[2 * (y0 - Y0):2 * (y1 - Y0), 2 * (x0 - X0):2 * (x1 - X0)]
    al = Image.fromarray(rgba[y0 - by:y1 - by, x0 - bx:x1 - bx, 3]).resize((rgb.shape[1], rgb.shape[0]), Image.BICUBIC)
    Image.fromarray(np.dstack([rgb, np.asarray(al)])).save(f'{OUT}/{name}.png')
    return [int(2 * x0), int(2 * y0)]
def run(fam=FAM, extra=None):
    """extra: {name: (plate name, rgba at x1 plate px, (bx, by) plate px)} (the Codex drawings)"""
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(f'{TMP}/in'); os.makedirs(OUT, exist_ok=True)
    boxes = json.load(open(f'{OUT}/boxes.json')) if os.path.exists(f'{OUT}/boxes.json') else {}
    metas = {}; patches = {}
    for pl, names in fam.items():
        plate = E.plate_arr(pl)
        if not os.path.exists(f'{OUT}/{pl}.png'): Image.fromarray(np.clip(plate + .5, 0, 255).astype(np.uint8)).save(f'{TMP}/in/{pl}.png'); metas[pl] = None
        sp = 'N4' if pl.startswith('N4') else 'E'; U = E.SPACE[sp][2]
        for n in names:
            rgba = np.asarray(Image.open(f'{E.ST}/{n}.png').convert('RGBA')); bx, by = E.BOXES[n]
            box = (int(round(bx * U)), int(round(by * U))); patches[n] = rgba; metas[n] = prep_patch(plate, rgba, box, n)
    for n, (pl, rgba, box) in (extra or {}).items():
        patches[n] = rgba; metas[n] = prep_patch(E.plate_arr(pl), rgba, box, n)
    esr(f'{TMP}/in', f'{TMP}/out')
    for n, m in metas.items():
        if m is None: shutil.copyfile(f'{TMP}/out/{n}.png', f'{OUT}/{n}.png')
        else: boxes[n] = finish_patch(patches[n], m, n)
    json.dump(boxes, open(f'{OUT}/boxes.json', 'w'), indent=0)
    shutil.rmtree(TMP, ignore_errors=True)
if __name__ == '__main__':
    run()
