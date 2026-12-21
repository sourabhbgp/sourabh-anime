"""Place the scene 2 R3b stills: E2 review copies get the rain layer baked (phase per still); 2x Real-ESRGAN
(realesr-animevideov3, as v5); frames/<id>.png with its json note written first (tmp + rename, never overwrite);
konte.json gets cuts S2-M1, S2-E2b, S2-M2, S2-E3b, S2-P right after S2-E1 (old S2-E2/E3/H cuts left as they are).
Run: .venv-parler/bin/python place.py"""
import json, os, subprocess, sys
import numpy as np, cv2
sys.path.insert(0, '.')
from lib import load, save
import rain
BOARD = '/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'
ESR = os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD = os.path.expanduser('~/tools/realesrgan/models')
SPEC = 'Spec: director/PLAN-S2-R3b.md. Build notes: work-s2r3b/ (1x stills in out/, layers in layers/).'
CUTS = [
 ('S2-M1', 1.2, [('S2-M1', 'M1', 'Morning 1', '5.95 to 7.15, in from E1 by a 15 f dissolve. High over the TV end, cool white daylight, grille shadow bars, closed book, short knitting. Plate is 9:16; the frame window is 91 % of it for the 2 % a second tilt down. No people.')]),
 ('S2-E2b', 3.4, [
   ('S2-E2b-base', 'E2b-base', 'Evening 2, rain', '7.65 to 8.05 and between Papa\'s mouth shapes to 9.35. Papa just in, damp, umbrella closed tip down; half-eaten plate; rain layer baked here (builder: layers/E2-rain-tile.png scrolled, x layers/E2-glass-mask.png).'),
   ('S2-E2b-papa-talk', 'E2b-papa-talk', 'Aur, taiyaari?', '8.05 to 9.35, lip flap with the base. Only his mouth changes.'),
   ('S2-E2b-armA', 'E2b-armA', 'Arm 1 (tired)', '9.40, on fours. Only the right forearm and fist; shoulder is the base\'s.'),
   ('S2-E2b-armB', 'E2b-armB', 'Arm 2', '9.53, on fours.'),
   ('S2-E2b-armC', 'E2b-armC', 'Arm 3, thumb half up', '9.67, on fours.'),
   ('S2-E2b-thumb', 'E2b-thumb', 'Only the thumb answers', '9.80 to 10.20. Eyes stay on the book.'),
   ('S2-E2b-thumb-smile', 'E2b-thumb-smile', 'Papa pleased', '10.20 on (0.4 s after the thumb). Only Papa\'s eyes, brows, mouth change; eyes open.'),
   ('S2-E2b-blink', 'E2b-blink', 'One blink', '10.50. Only the boy\'s eyes.')]),
 ('S2-M2', 1.2, [('S2-M2', 'M2', 'Morning 2', '11.55 to 12.75. Seat height by the sofa arm: half a sweater knitted, the shawl folded, grille bars. Plate 9:16; window 91 % for the 2 % a second sideways slide. No people.')]),
 ('S2-E3b', 3.6, [
   ('S2-E3b-base', 'E3b-base', 'Evening 3, thumb already up', '13.25 to 13.65. Night, shawl open in front, full plate, Papa in the warm arch (layer: layers/E3-papa-neutral.png over layers/E3-empty.png).'),
   ('S2-E3b-papa-chin', 'E3b-papa-chin', 'Papa lifts his chin', '13.65 to 14.35. His head from the chin drawing; body locked.'),
   ('S2-E3b-papa-smile', 'E3b-papa-smile', 'Papa is pleased', '14.35 to 14.75. Chin head with only eyes, brows, mouth changed; eyes open.'),
   ('S2-E3b-papa-turn', 'E3b-papa-turn', 'Papa turns away', '14.75 to 15.05, half behind the arch\'s left edge; his layer (layers/E3-papa-turn.png) fades over 6 f to the empty arch.'),
   ('S2-E3b-empty', 'E3b-empty', 'Thumb up, nobody there', '15.25 to 16.05.'),
   ('S2-E3b-down1', 'E3b-down1', 'Thumb comes down 1', '16.05. Only forearm and hand.'),
   ('S2-E3b-down2', 'E3b-down2b', 'Thumb comes down 2', '16.32.'),
   ('S2-E3b-down3', 'E3b-down3', 'Hand on the table edge', '16.58 to 16.85, by the plate; eyes still on the book.')]),
 ('S2-P', 2.2, [
   ('S2-P-contact', 'P-contact', 'Fingertips on the far rim', '16.85 to 17.15, cut on action from E3. Full plate; the tips of four fingers against the outside of the rim.'),
   ('S2-P-slide-mid', 'P-slide-mid', 'Slide', '17.15 to 17.40. Plate moved by code (same pixels, layer layers/P-plate.png over layers/P-table.png), hand drawn at the new rim.'),
   ('S2-P-slide-end', 'P-slide-end', 'A hand\'s width away', '17.40 to 17.85 and after the breath to 19.05. Eyes now on the food.'),
   ('S2-P-breath', 'P-breath', 'One breath', 'peak of 17.85 to 18.85 (builder: 4 in-betweens = blends of the lift). Shoulders and shawl up 1 % by code; head, hands, plate fixed.')]),
]
os.makedirs('out2x', exist_ok=True); os.makedirs('review1x', exist_ok=True)
placed = []
for ci, (cut, secs, items) in enumerate(CUTS):
    for k, (fid, src, name, note) in enumerate(items):
        s1 = f'out/{src}.png'
        if cut == 'S2-E2b':
            r = f'review1x/{src}.png'; save(rain.bake(load(s1), phase=0.13 * k), r); s1 = r
        x2 = f'out2x/{fid}.png'
        subprocess.run([ESR, '-i', s1, '-o', x2, '-m', MOD, '-n', 'realesr-animevideov3', '-s', '2'], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dst = f'{BOARD}/frames/{fid}.png'
        assert not os.path.exists(dst), dst + ' exists: never overwrite'
        json.dump({'by': 's2r3b-art', 'note': f'{note} {SPEC}', 'source': f'work-s2r3b/{x2}'}, open(f'{BOARD}/frames/{fid}.json', 'w'))
        img = cv2.imread(x2); cv2.imwrite(f'{BOARD}/frames/.{fid}.tmp.png', img); os.replace(f'{BOARD}/frames/.{fid}.tmp.png', dst)
        placed.append((cut, fid)); print(fid, img.shape)
p = f'{BOARD}/konte.json'; raw = open(p, encoding='utf-8').read(); kj = json.loads(raw)
ids = [c['id'] for c in kj['cuts']]
assert not any(c[0] in ids for c in CUTS), 'cuts exist'
at = ids.index('S2-E1') + 1
for cut, secs, items in reversed(CUTS):
    kj['cuts'].insert(at, {'id': cut, 'secs': secs, 'panels': [{'img': f'frames/{f}.png', 'name': n, 'note': f'{t} {SPEC}'} for f, _, n, t in items]})
open(f'{BOARD}/.konte.tmp', 'w', encoding='utf-8').write(json.dumps(kj, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
os.replace(f'{BOARD}/.konte.tmp', p)
print('konte cuts:', [c['id'] for c in kj['cuts'] if c['id'].startswith('S2')])
