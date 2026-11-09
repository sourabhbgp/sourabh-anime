"""Scene 1 pats and fall, upload sheets (2026-11-04). The SAME crop repeated, one sheet per action, ChatGPT edits in place.
P1 S1-04c, P2 S1-12b (mark-free plates), F1 S1-07k1 key: 4x2, 1536x1024, cells 368x488. P3 S1-05b forearm: 2 cols x 4 rows
portrait 1024x1536, cells 488x364, wiggle mark painted out first (plate kept at build/fall/pats/S1-05b-clean.png)."""
import os, json
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.abspath(os.path.join(HERE, '../../..'))
G = 16
def clean05():
    im = cv2.imread(os.path.join(PRJ, 'build/up/S1-05b.png')); h, w = im.shape[:2]
    a, b, c, d = 1652, 1732, 1234, 1314                 # the three wiggle strokes right of her fingertips (x3 plate px)
    sub = cv2.cvtColor(im[a:b, c:d], cv2.COLOR_BGR2HSV)
    m = (((sub[..., 2] > 200) & (sub[..., 1] < 95)) | (sub[..., 2] < 130)).astype(np.uint8) * 255
    m[1716 - a:, :1256 - c] = 0                         # her fingertip outline is not a mark
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=4)
    mask = np.zeros((h, w), np.uint8); mask[a:b, c:d] = m
    res = cv2.inpaint(im, mask, 9, cv2.INPAINT_TELEA)
    out = os.path.join(PRJ, 'build/fall/pats/S1-05b-clean.png'); cv2.imwrite(out, res)
    return out
SH = {
 'P1': ('build/up-clean/S1-04c.png', (0, 560, 700, 1488), (1536, 1024, 4, 368, 488)),
 'P2': ('build/up-clean/S1-12b.png', (0, 560, 700, 1488), (1536, 1024, 4, 368, 488)),
 'P3': (None, (690, 1380, 1398, 1908), (1024, 1536, 2, 488, 364)),
 'F1': ('board/chatgpt/fall-fix/cells/S1-07k1.png', (0, 205, 468, 825), (1536, 1024, 4, 368, 488)),
}
meta = {}
for n, (src, r, (Wd, Ht, nc, CW, CH)) in SH.items():
    p = clean05() if src is None else os.path.join(PRJ, src)
    c = Image.open(p).convert('RGB').crop(r).resize((CW, CH), Image.LANCZOS)
    s = Image.new('RGB', (Wd, Ht), 'white')
    for i in range(8):
        s.paste(c, (G + (i % nc) * (CW + G), G + (i // nc) * (CH + G)))
    s.save(os.path.join(HERE, f'sheet-{n}.png')); meta[n] = dict(src=os.path.relpath(p, PRJ), region=r, cols=nc, cell=[CW, CH], gutter=G)
json.dump(meta, open(os.path.join(HERE, 'sheets.json'), 'w'), indent=1)
