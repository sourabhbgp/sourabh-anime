"""S1-29-B step 1: the key frame (plate + warm open room + arm A's base figure with feet ON the sill) and the
5x2 sheet template pre-filled with it. Plate px = 2x master. Run: prod/lib/py prod/cuts/S1-29-B/b1.py"""
import sys, os; sys.path.insert(0, 'prod/lib'); import s1lib as L, numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image
D = 'prod/cuts/S1-29-B/'; A = D + 'assets/'; T = '/tmp/s1lib/s29b/'
DOOR = [2545, 382, 571, 993]                 # arm A's door rectangle (x, y, w, h), plate px
FIG = [2682, 432 + 32]                       # arm A's base figure box, moved 32 px down: toes on the sill (y 1366)
FEET = [2837.0, 1366.0]
RG = [2512, 360, 3136, 1400]                 # sheet cell region, plate px (624 x 1040)
CW, CH, COLS, ROWS, SW, SH = 306, 510, 5, 2, 1536, 1024
def cellxy(i): return (i % COLS) * 307, (i // COLS) * 514
if __name__ == '__main__':
    P = L.load(A + 'plate.png')
    # ---- room: arm A's warm open room (made from its base drawing), kept as OUR file; floor band lifted so a floor reads
    if not os.path.exists(D + 'room-src.png'):
        O = L.load('/tmp/s1lib/s29/openplate.png'); L.save(cv2.resize(O[123:1612, 2146:3002], (571, 993), interpolation=cv2.INTER_AREA), D + 'room-src.png')
    R = L.load(D + 'room-src.png'); y = np.arange(993, dtype=np.float32)
    g = np.clip((y - 915) / 55, 0, 1) * (y < 974)            # floor: from the wall line (plate y 1297) to the sill
    lift = 1 + 0.55 * g; inner = np.zeros((993, 571), bool); inner[:974, 8:548] = True
    R2 = R.copy(); R2[inner] = np.clip(R * lift[:, None, None] + (10 * g)[:, None, None] * np.float32([1.0, 0.6, 0.3]), 0, 255)[inner]
    L.save(R2, A + 'door-open.png')
    E = P.copy(); E[DOOR[1]:DOOR[1] + 993, DOOR[0]:DOOR[0] + 571] = R2; L.save(E, T + 'empty-open.png')
    # ---- key figure (arm A base layer) full frame
    a = np.asarray(Image.open('prod/cuts/S1-29/assets/amma-base.png'), np.float32); h, w = a.shape[:2]
    FGf = E.copy(); M = np.zeros(P.shape[:2], np.float32)
    FGf[FIG[1]:FIG[1] + h, FIG[0]:FIG[0] + w] = a[..., :3]; M[FIG[1]:FIG[1] + h, FIG[0]:FIG[0] + w] = a[..., 3] / 255
    # ---- contact shadow (multiply map)
    yy, xx = np.mgrid[0:P.shape[0], 0:P.shape[1]].astype(np.float32)
    S = 1 - 0.5 * np.exp(-(((xx - FEET[0]) / 150) ** 2 + ((yy - 1358) / 13) ** 2)); S[:DOOR[1]] = 1; S[1376:] = 1
    np.save(T + 'shadow.npy', S); np.save(T + 'key-m.npy', M); L.save(FGf, T + 'key-fg.png')
    K = L.paste(E * S[..., None], FGf, M); L.save(K, T + 'key-full.png')
    x0, y0, x1, y1 = RG
    def cell(src): return Image.fromarray(np.clip(src[y0:y1, x0:x1], 0, 255).astype(np.uint8)).resize((CW, CH), Image.LANCZOS)
    sheet = Image.new('RGB', (SW, SH), 'white'); c = cell(K)
    for i in range(10): sheet.paste(c, cellxy(i))
    sheet.save(D + 'sheet-template.png'); cell(P).save(D + 'ref-closed.png')
    Image.fromarray(np.clip(K[y0:y1, x0:x1], 0, 255).astype(np.uint8)).save(D + 'ref-key-big.png')
    ys, xs = np.where(M > 0.5); print('figure x %d..%d y %d..%d  height %.0f master px, opening 976 plate px -> %.3f' % (xs.min(), xs.max(), ys.min(), ys.max(), (ys.max() - ys.min()) / 2, (ys.max() - ys.min()) / 976))
