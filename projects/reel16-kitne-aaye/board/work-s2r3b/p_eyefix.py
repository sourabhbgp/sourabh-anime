"""P slide end: his LEFT eye (picture right) came back gold from Codex; recolour its iris to the master's brown.
Iris = saturated warm pixels inside the eye box; each is mapped by luminance onto the master's brown iris colours."""
from lib import *
A = load('P-master-d.png'); E = load('out/P-slide-end.png')
def iris(img, box):
    x0, y0, x1, y1 = box; c = img[y0:y1, x0:x1]
    hsv = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    return (hsv[..., 1] > 90) & (hsv[..., 0] < 30) & (hsv[..., 2] > 40) & (hsv[..., 2] < 250)
BOXM = (680, 405, 745, 455); BOXE = (668, 426, 738, 462)
mm = iris(A, BOXM); src = A[BOXM[1]:BOXM[3], BOXM[0]:BOXM[2]][mm]
me = iris(E, BOXE)
# skin is also warm: keep only pixels darker/more saturated than the face skin around (skin V > 200 in this light)
c = E[BOXE[1]:BOXE[3], BOXE[0]:BOXE[2]]
hsv = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
me &= (hsv[..., 1] > 150) | (hsv[..., 2] < 170)
print('master iris px', mm.sum(), 'end iris px', me.sum(), 'master mean', src.mean(0).round(), 'end mean', c[me].mean(0).round())
Ls = src.mean(1); Le = c[me].mean(1)
order = np.argsort(Ls); Lsort = Ls[order]
idx = np.clip(np.searchsorted(Lsort, Le * (Lsort.mean() / Le.mean())), 0, len(order) - 1)
new = c.copy(); new[me] = src[order][idx]
m = feather(me.astype(np.uint8), 1)[..., None]
E[BOXE[1]:BOXE[3], BOXE[0]:BOXE[2]] = c * (1 - m) + new * m
save(E, 'out/P-slide-end.png')
