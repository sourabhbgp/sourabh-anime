"""Fix round 3 art (FIXES-S2V5-V3.md, Art: A1, B4, B5, B6, step0): place the picked 2x stills as frames/<id>-r3.png
(new names, nothing overwritten; json note written before the png, tmp + rename), konte.json S2-E3 updated (turn34 and
step3 slots point at r3, step0 / step2b / exit3 inserted in walk order; the r2 files stay on disk), proof that every still
equals the approved empty-arch still outside its figure matte, and a 1:1 strip of the whole exit in order.
Run: .venv-parler/bin/python place_r3.py
"""
import json, os
import numpy as np, cv2

os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
W3 = 'work-s2v5-r3'
PICK = {  # id -> (picked composite in out2x, konte name, note)
 'S2-E3-turn34': ('e3-turn34-r3b', 'Papa turns to go',
                  '11.00+. B5: turn34 with the bag already at the back of his hip on the picture-right side and the strap over the same shoulder as in step1 (no bag jump into step1). Pose, face, feet as r2.'),
 'S2-E3-step0': ('e3-step0-d', 'Papa shifts his weight',
                 'In-between turn34 to step1, 2 f: weight onto the picture-right foot, the picture-left heel lifting on the same toe spot, body leaning a little to picture left.'),
 'S2-E3-step2b': ('e3-step2b-d', 'Papa walks 2b',
                  'B4: passing pose between step2 and step3, 3 f: front foot of step2 still planted on its spot, back foot passing, body and head halfway (head centre 1x x 82, halfway 83), head turning from profile to three-quarter back.'),
 'S2-E3-step3': ('step3-r3', 'Papa walks out',
                 'A1: step3 with the hole in his back closed: the vest continuous to the strap, the far arm joined to the shoulder (round 2 matte lost the dark vest over the dark almirah; same Codex drawing, matte filled).'),
 'S2-E3-exit3': ('e3-exit3-a', 'Papa is gone but a leg',
                 'B6: only his trailing leg (heel up, toes last) and the bag at the left edge, 3 f before the empty doorway.'),
}
A2 = cv2.imread('frames/S2-H-thumb-up-r1.png')
for fid, (src, name, note) in PICK.items():
    img = cv2.imread(f'{W3}/out2x/{src}.png'); assert img.shape == (3342, 1882, 3), (src, img.shape)
    m = cv2.imread(f'{W3}/masks/{src}-2x.png', 0)
    outside = int(np.abs(img.astype(int) - A2.astype(int)).max(axis=2)[m == 0].max())
    dst = f'frames/{fid}-r3.png'
    assert not os.path.exists(dst), dst + ' exists: never overwrite'
    json.dump({'by': 's2art3', 'note': f'Fix round 3 (video): {note}', 'source': f'{W3}/out2x/{src}.png'}, open(f'frames/{fid}-r3.json', 'w'))
    cv2.imwrite(f'frames/.{fid}-r3.tmp.png', img); os.replace(f'frames/.{fid}-r3.tmp.png', dst)
    print(fid, 'placed; max diff outside the matte vs thumb-up-r1:', outside)

p = 'konte.json'; raw = open(p, encoding='utf-8').read(); k = json.loads(raw)
c = next(c for c in k['cuts'] if c['id'] == 'S2-E3'); pans = c['panels']
P = lambda fid: {'img': f'frames/{fid}-r3.png', 'name': PICK[fid][1], 'note': PICK[fid][2]}
idx = lambda img: next(n for n, q in enumerate(pans) if q['img'] == img)
pans[idx('frames/S2-E3-turn34-r2.png')] = P('S2-E3-turn34')
pans.insert(idx('frames/S2-E3-turn34-r3.png') + 1, P('S2-E3-step0'))
pans.insert(idx('frames/S2-E3-step2-r2.png') + 1, P('S2-E3-step2b'))
pans[idx('frames/S2-E3-step3-r2.png')] = P('S2-E3-step3')
pans.insert(idx('frames/S2-E3-step3-r3.png') + 1, P('S2-E3-exit3'))
open('.konte.tmp', 'w', encoding='utf-8').write(json.dumps(k, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
os.replace('.konte.tmp', p)
print('S2-E3 panels:', [q['img'].split('/')[-1] for q in pans])

ORDER = ['S2-E3-papa-smile-r1', 'S2-E3-turn34-r3', 'S2-E3-step0-r3', 'S2-E3-step1-r2', 'S2-E3-step2-r2', 'S2-E3-step2b-r3',
         'S2-E3-step3-r3', 'S2-E3-exit3-r3', 'S2-H-thumb-up-r1']
tiles = []
for f in ORDER:
    t = cv2.imread(f'frames/{f}.png')[520:1960, 0:760].copy()
    cv2.putText(t, f.replace('S2-E3-', '').replace('S2-H-', ''), (14, 44), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
    tiles.append(np.pad(t, ((0, 0), (0, 8), (0, 0)), constant_values=255))
cv2.imwrite(f'{W3}/strip-r3.jpg', np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 92])
print('strip', f'{W3}/strip-r3.jpg')
