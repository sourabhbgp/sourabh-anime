"""Fix round 2 art (FIXES-S2V5-V1.md: B5, B6, B10, E): place the picked 2x stills as frames/<id>-r2.png (new ids, nothing
approved is overwritten), json sidecars, konte.json panels inserted beside their neighbours (Studio shows them as to
review), and a 1:1 strip of every new drawing with its neighbours. Run: .venv-parler/bin/python place_r2.py
"""
import json, os
import numpy as np, cv2

os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
W2 = 'work-s2v5-r2'
# id -> (picked 2x composite, note)
PICK = {
 'S2-H-down2a': ('h-down2a-ts-b', 'B5: thumb coming down, 1/3 of the way from down2 to down3; fist opening, hand in front of his stomach.'),
 'S2-H-down2b': ('h-down2b-ts-a', 'B5: thumb coming down, 2/3 of the way; hand settling on his lap just above the table.'),
 'S2-E1-handmid': ('e-handmid-ts-a', 'B6: empty right hand halfway from mouth to table (1.30), held 3 frames.'),
 'S2-H-breath': ('h-breath', 'B10: the final push still (builder push3-clean) with shoulders and shawl up 1 % of the height (33 px); head, hands, room unchanged.'),
 'S2-E3-turn34': ('e3-turn34-b', 'E: Papa turns three-quarter toward picture left on his spot, bag on the strap, small smile.'),
 'S2-E3-step1': ('e3-step1-c', 'E: stride 1, back foot planted where he stood, front foot lifting; arm with the watch swings back.'),
 'S2-E3-step2': ('e3-step2-b', 'E: stride 2, front foot planted below the left door handle, back heel up; watch arm swings forward.'),
 'S2-E3-step3': ('e3-step3-b', 'E: stride 3, half out of frame at the left edge, back foot passing.'),
}
# the rug-fringe stroke left of the handmid elbow (a leftover of the master's arm outline): inpaint the dark pixels only
hm = cv2.imread(f'{W2}/out2x/e-handmid-ts-a.png')
box = np.zeros(hm.shape[:2], np.uint8); box[1872:1897, 596:621] = 1
dark = ((hm.mean(axis=2) < 90) & (box > 0)).astype(np.uint8)
dark = cv2.dilate(dark, np.ones((3, 3), np.uint8)) * box
hm = cv2.inpaint(hm, dark, 3, cv2.INPAINT_TELEA)
cv2.imwrite(f'{W2}/out2x/e-handmid-ts-a-clean.png', hm)
print('handmid stroke px', int(dark.sum()))
PICK['S2-E1-handmid'] = ('e-handmid-ts-a-clean', PICK['S2-E1-handmid'][1])

for fid, (src, note) in PICK.items():
    dst = f'frames/{fid}-r2.png'
    assert not os.path.exists(dst), dst + ' exists: never overwrite'
    img = cv2.imread(f'{W2}/out2x/{src}.png'); assert img.shape == (3342, 1882, 3), (src, img.shape)
    cv2.imwrite(f'frames/.{fid}-r2.tmp.png', img); os.replace(f'frames/.{fid}-r2.tmp.png', dst)
    json.dump({'by': 's2art', 'note': f'Fix round 2 (video): {note}', 'source': f'work-s2v5-r2/out2x/{src}.png'}, open(f'frames/{fid}-r2.json', 'w'))

# konte: insert after the named neighbour; the exit set replaces the exit1/exit2 slots (their files stay on disk)
NEW = {  # cut -> [(after img, [(fid, name, note)])]
 'S2-E1': [('frames/S2-E1-bite.png', [('S2-E1-handmid', 'Hand back down, empty', '1.30. In-between, held 3 frames. ' + PICK['S2-E1-handmid'][1])])],
 'S2-H': [('frames/S2-H-down2-r1.png', [('S2-H-down2a', 'Thumb comes down 2a', '12.80+. In-between on fours. ' + PICK['S2-H-down2a'][1]),
                                         ('S2-H-down2b', 'Thumb comes down 2b', 'In-between on fours. ' + PICK['S2-H-down2b'][1])]),
          ('frames/S2-H-push3-r1.png', [('S2-H-breath', 'The breath', '16.00, eased in and out. ' + PICK['S2-H-breath'][1])])],
}
EXIT = [('S2-E3-turn34', 'Papa turns to go', '11.00+. ' + PICK['S2-E3-turn34'][1]),
        ('S2-E3-step1', 'Papa walks 1', PICK['S2-E3-step1'][1]), ('S2-E3-step2', 'Papa walks 2', PICK['S2-E3-step2'][1]),
        ('S2-E3-step3', 'Papa walks out', PICK['S2-E3-step3'][1] + ' Replaces exit1-r1/exit2-r1 (kept on disk).')]
p = 'konte.json'; raw = open(p, encoding='utf-8').read(); k = json.loads(raw)
for c in k['cuts']:
    pans = c['panels']
    for after, items in NEW.get(c['id'], []):
        i = next(n for n, q in enumerate(pans) if q['img'] == after)
        pans[i + 1:i + 1] = [{'img': f'frames/{f}-r2.png', 'name': nm, 'note': nt} for f, nm, nt in items]
    if c['id'] == 'S2-E3':
        old = [n for n, q in enumerate(pans) if 'exit' in q['img']]
        assert old, 'no exit slots'
        pans[old[0]:old[-1] + 1] = [{'img': f'frames/{f}-r2.png', 'name': nm, 'note': nt} for f, nm, nt in EXIT]
open('.konte.tmp', 'w', encoding='utf-8').write(json.dumps(k, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
os.replace('.konte.tmp', p)

# strip: 1:1 crops of every new drawing between its neighbours
def crop(path, b):
    x0, y0, x1, y1 = b; return cv2.imread(path)[y0:y1, x0:x1]
F = lambda f: f'frames/{f}.png'
rows = [
 ([F('S2-H-down2-r1'), F('S2-H-down2a-r2'), F('S2-H-down2b-r2'), F('S2-H-down3-r1')], (560, 1500, 1160, 2100)),
 ([F('S2-E1-bite'), F('S2-E1-handmid-r2'), F('S2-E1-master')], (380, 1300, 1180, 2100)),
 ([f'{W2}/push3-clean.png', F('S2-H-breath-r2')], (560, 1100, 1560, 2000)),
 ([F('S2-E3-papa-smile-r1'), F('S2-E3-turn34-r2'), F('S2-E3-step1-r2'), F('S2-E3-step2-r2'), F('S2-E3-step3-r2'), F('S2-H-thumb-up-r1')], (0, 520, 760, 1960)),
]
out = []
for paths, b in rows:
    r = np.hstack([crop(q, b) for q in paths]); out.append(r)
wmax = max(r.shape[1] for r in out)
strip = np.vstack([np.pad(r, ((0, 12), (0, wmax - r.shape[1]), (0, 0)), constant_values=255) for r in out])
cv2.imwrite(f'{W2}/strip-r2.jpg', strip, [cv2.IMWRITE_JPEG_QUALITY, 92])
print('placed', len(PICK), 'strip', strip.shape)
