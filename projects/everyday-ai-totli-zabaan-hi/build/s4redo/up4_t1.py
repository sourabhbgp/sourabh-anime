"""T1 peak in the MED room: board/chatgpt/s4-final/N4-PEAK-room.png (head pixels identical to N4-PEAK-dry, checked: 0 diff on the head, the
room redrawn in the medium set). No PK_GAIN on this plate (make_hf_e6: no gain with the room plate), so the gained k- patches are divided
back by it, laid on the room plate, Real-ESRGAN x2 and cut (as up4.py). The stop face (cx-peak-stop) is ungained from up4/.
Tears that catch the lamp (lamp at picture right): every tear tier gets a thin warm specular line on its lamp side and a soft glow.
Out: up4t1/ (N4-PEAK-room.png, k-*.png, cx-peak-stop.png, boxes.json)."""
import json, os, shutil
import numpy as np
from PIL import Image, ImageFilter
import e6port as E, up4
OUT = E.HERE + '/up4t1'; up4.OUT = OUT; up4.TMP = OUT + '/tmp'
G = E.PK_GAIN
ROOM = f'{E.PRJ}/board/chatgpt/s4-final/N4-PEAK-room.png'
NAMES = ['k-press', 'k-aa', 'k-ee', 'k-half', 'k-ta', 'k-blink', 'k-blink-wet', 'k-squeeze-wet'] + [f'k-tear{k}' for k in range(1, 9)]
def lit(rgba):
    """warm specular on a tear patch (x2 px): the tear line = darker-than-skin pixels under the alpha; highlight 2 px to the lamp side"""
    a = rgba[..., 3].astype(np.float32) / 255; rgb = rgba[..., :3].astype(np.float32)
    lum = rgb.mean(2); skin = np.median(lum[a > .5]) if (a > .5).any() else lum.mean()
    line = np.clip((skin - lum - 4) / 25, 0, 1) * (a > .3)                     # the drawn wet line
    li = Image.fromarray((line * 255).astype(np.uint8))
    core = np.asarray(li.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    core = np.roll(core, 3, 1)                                                  # on the lamp side of the line
    glow = np.asarray(li.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(6)), np.float32) / 255
    warm = np.float32((255, 236, 196))
    k = np.clip(core * 1.6, 0, .85)[..., None]; g = np.clip(glow * .45, 0, .35)[..., None]
    out = rgb * (1 - k) + warm * k; out = out + (warm - out) * g * .6
    al = np.maximum(a, np.clip(glow * .6, 0, 1) * (a > 0.01))                    # the glow may spread a hair past the old alpha
    return np.dstack([np.clip(out, 0, 255), al * 255]).astype(np.uint8)
def run():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(f'{up4.TMP}/in')
    room = np.asarray(Image.open(ROOM).convert('RGB'), np.float32)
    Image.fromarray(room.astype(np.uint8)).save(f'{up4.TMP}/in/N4-PEAK-room.png')
    dry = np.asarray(Image.open(f'{E.UP}/N4-PEAK-dry.png').convert('RGB'), np.float32)
    same = Image.fromarray(((np.abs(room - dry).mean(2) < 10) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(2))
    same = np.asarray(same, np.float32) / 255                       # 1 where the room plate still has the old pixels (her head): patches only paint there
    metas, patches, boxes = {}, {}, {}
    for n in NAMES:
        p = np.asarray(Image.open(f'{E.ST}/{n}.png').convert('RGBA')).astype(np.float32)
        p[..., :3] = np.clip(p[..., :3] / G, 0, 255); p = p.astype(np.uint8)
        bx, by = E.BOXES[n]; box = (int(round(bx * 3)), int(round(by * 3)))
        h, w = p.shape[:2]; p[..., 3] = (p[..., 3] * same[box[1]:box[1] + h, box[0]:box[0] + w]).astype(np.uint8)
        patches[n] = p; metas[n] = up4.prep_patch(room, p, box, n)
    up4.esr(f'{up4.TMP}/in', f'{up4.TMP}/out')
    shutil.copyfile(f'{up4.TMP}/out/N4-PEAK-room.png', f'{OUT}/N4-PEAK-room.png')
    for n, m in metas.items():
        boxes[n] = up4.finish_patch(patches[n], m, n)
        if n.startswith('k-tear'):
            Image.fromarray(lit(np.asarray(Image.open(f'{OUT}/{n}.png')))).save(f'{OUT}/{n}.png')
    b4 = json.load(open(f'{E.HERE}/up4/boxes.json'))
    s = np.asarray(Image.open(f'{E.HERE}/up4/cx-peak-stop.png')).astype(np.float32); s[..., :3] = np.clip(s[..., :3] / G, 0, 255)
    sx, sy = b4['cx-peak-stop']; sh, sw = s.shape[:2]
    same6 = np.asarray(Image.fromarray((same * 255).astype(np.uint8)).resize((same.shape[1] * 2, same.shape[0] * 2), Image.BILINEAR), np.float32) / 255
    s[..., 3] *= same6[sy:sy + sh, sx:sx + sw]                     # the Codex face carried the old room's pillow at its edge: head only
    Image.fromarray(s.astype(np.uint8)).save(f'{OUT}/cx-peak-stop.png'); boxes['cx-peak-stop'] = b4['cx-peak-stop']
    json.dump(boxes, open(f'{OUT}/boxes.json', 'w'), indent=0); shutil.rmtree(up4.TMP)
if __name__ == '__main__':
    run()
