"""Scene 3 round 1: the few in-between states the stills do not have, all made only from the approved layers (no new drawing). 1x into src1x/, then up2x.sh.
S3-1: the finger pass, hand to palm, the book's slide frame by frame (board/work-s3 s31_plates.plate + hands.lay). S3-2: Papa sliding in, the half corner look, the blinks."""
import sys, os; import numpy as np, cv2; from PIL import Image
R16 = '/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; OUT = R16 + 'video/s3r1/work/src1x/'
sys.dont_write_bytecode = True; os.chdir(R16 + 'board/work-s3'); sys.path.insert(0, '.')
from scipy.interpolate import PchipInterpolator
import s31_plates as sp
rgba = lambda p: np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
rgb = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def save(a, n): Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8)).save(OUT + n + '.png')
def lay(base, E, f, dx=0, dy=0, sh=(-9, 8)):                     # hands.lay, sub-pixel offsets allowed
    h, w = f.shape; T = lambda a, x, y: cv2.warpAffine(a, np.float32([[1, 0, x], [0, 1, y]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    s = cv2.GaussianBlur(T(f, dx + sh[0], dy + sh[1]), (0, 0), 5) * .42; b = base * (1 - s[..., None]) + np.array([24, 34, 56]) * s[..., None]
    m = T(f, dx, dy)[..., None]; return b * (1 - m) + T(E, dx, dy) * m
def hand(n):
    a = rgba(f'layers/{n}.png'); return a[..., :3], a[..., 3] / 255
Pm = hand('1-palm')
def like(a):
    E, f = a; R, g = Pm; k = np.median(R[(g > .9) & (R[..., 0] > 225)], 0) / np.median(E[(f > .9) & (E[..., 0] > 225)], 0); return np.clip(E * k, 0, 255), f
A, Md, En = like(hand('1-finger')), like(hand('1-palm-mid')), like(hand('1-palm-end'))
pl = lambda x: np.asarray(sp.plate(x)).astype(np.float32)
# checks against the approved stills
for n, im in (('1-finger-b', lay(pl(.38), *A, dx=40)), ('1-palm', lay(pl(.38), *Pm)), ('1-slide1', lay(pl(.34), *Md, dx=94)), ('1-slide2', lay(pl(.24), *Md)), ('1-slide3', lay(pl(.14), *En, dx=38)), ('1-rest', lay(pl(.10), *En))):
    d = np.abs(im - rgb(f'out/{n}.png')).max(2); print(n, 'max diff', d.max().round(1), 'px>6', int((d > 6).sum()))
P38 = pl(.38); sm = lambda x: x * x * (3 - 2 * x)
for f in range(14, 28, 2): save(lay(P38, *A, dx=80 * sm((f - 12) / 14)), f'1-f{f:03d}')              # finger pass on twos, lands at 26
for f, dx, dy in ((51, 72, 0), (52, 48, 0), (53, 20, 0)): save(lay(P38, *A, dx=dx, dy=dy, sh=(-11, 11)), f'1-f{f:03d}')   # hand leaves the line
for f, dx in ((54, 22), (55, 7)): save(lay(P38, *Pm, dx=dx), f'1-f{f:03d}')
X = PchipInterpolator([56, 60, 63, 66, 69], [.38, .34, .24, .14, .10])
for f in range(57, 69):
    x = float(X(f)); xp = round(x * 941); p = pl(xp / 941)
    if x > .239: im = lay(p, *Md, dx=xp - round(.24 * 941))
    else: im = lay(p, *En, dx=xp - round(.10 * 941))
    a = np.asarray(im); red = int(((a[..., 0] > 150) & (a[..., 1] < 90) & (a[..., 2] < 95)).sum()); print(f, round(x, 3), 'red px', red); save(im, f'1-f{f:03d}')
# S3-2 (an arm layer only ever moves right of its own place: moved left, its cut end would show at the frame edge)
def over(b, L, dy=0):
    a = L[..., 3:] / 255; h, w = a.shape[:2]; o = b.copy(); o[dy:dy + h, :w] = o[dy:dy + h, :w] * (1 - a) + L[..., :3] * a; return o
read = rgb('out-fix/2-read.png'); Pin, Bf = rgba('layers-fix/2-papa-in.png'), rgba('layers-fix/2-boy-front-read.png')
# the coat's back edge had a 4 px jog at y 1000 and hung 4 px over the desk line: one straight edge, cut at the desk
Pin[1000:1368, 204:209, :3] = Pin[1000:1368, 203:204, :3]; Pin[1000:1368, 209:211, :3] = (12, 12, 22); Pin[1000:1368, 204:211, 3] = 255; Pin[1368:, :, 3] = 0
print('papa layer right edge', np.nonzero(Pin[..., 3].max(0) > 20)[0].max())
for i, f in enumerate(range(99, 106)):
    u = (i + 1) / 8; e = 1 - (1 - u) ** 2.2; dx = -430 * (1 - e)
    L = cv2.warpAffine(Pin, np.float32([[1, 0, dx], [0, 1, 0]]), (Pin.shape[1], Pin.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    save(over(over(read, L), Bf), f'2-in{f}'); print('papa', f, round(dx))
save(over(read, rgba('layers/2-boy-read-corner-half.png'), 110), '2-corner-half')
for n in ('bend', 'shawl-talk', 'shawl-smile', 'shawl-oo'): save(over(rgb(f'out-fix/2-{n}.png'), rgba('layers/2-boy-blink.png'), 110), f'2-{n}-blink')
save(over(rgb('out-fix/2-lift-talk.png'), rgba('layers/2-papa-lift-smile.png'), 110), '2-lift-smile')
