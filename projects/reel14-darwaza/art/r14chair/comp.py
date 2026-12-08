"""S4-03r chair shot: register each Codex in-place edit to the locked key K and paste back only its moving part.
arm edits: diff inside the right-arm zone (face ellipse and, except for w, the phone hand kept from K).
face edits: eyes+brows box and mouth box only, registered on the head.
Usage: comp.py arm <edit> <out> [--phone]   |   comp.py face <edit> <out>   |   comp.py stack <out> <base> <layer.npz>..."""
import sys, cv2, numpy as np, scipy.ndimage as nd

K = cv2.imread('K.png')
H, W = K.shape[:2]
g = lambda x: cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]
FACE_ELL = ((xx - 300) / 175.0) ** 2 + ((yy - 560) / 215.0) ** 2 <= 1
PHONE = (xx >= 438) & (xx < 590) & (yy >= 520) & (yy < 890)
ARM_ZONE = (xx < 730) & (yy >= 560) & ~FACE_ELL
EYES = (xx >= 180) & (xx < 438) & (yy >= 425) & (yy < 580)
MOUTH = (xx >= 285) & (xx < 418) & (yy >= 625) & (yy < 720)


def register(E, keep):
    Wm = np.eye(2, 3, dtype=np.float32)
    _, Wm = cv2.findTransformECC(g(K), g(E), Wm, cv2.MOTION_AFFINE,
                                 (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), keep.astype(np.uint8), 5)
    Er = cv2.warpAffine(E, Wm, (W, H), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    pts = np.stack([xx, yy, np.ones_like(xx)], -1).astype(np.float32)
    shift = float(np.linalg.norm(pts @ Wm.T - np.stack([xx, yy], -1), axis=-1).max())
    return Er, shift


def arm(edit, out, phone=False):
    E = cv2.imread(edit)
    zone = ARM_ZONE.copy()
    if not phone:
        zone &= ~PHONE
    keep = ~(ARM_ZONE | PHONE)
    Er, shift = register(E, keep)
    d = cv2.GaussianBlur(np.abs(K.astype(float) - Er.astype(float)).mean(2), (0, 0), 2) > 14
    d &= zone
    d = nd.binary_closing(d, iterations=10); d = nd.binary_fill_holes(d)
    lab, n = nd.label(d)  # drop specks: keep components over 1500 px
    if n:
        sizes = nd.sum(d, lab, range(1, n + 1)); d = np.isin(lab, 1 + np.flatnonzero(sizes > 1500))
    d = nd.binary_dilation(d, iterations=8) & nd.binary_erosion(zone, iterations=3)
    m = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 3)
    m[~zone] = 0
    save(out, Er, m, shift)


def arm2(edit, out, plate, phone=False):
    """only the right arm itself (skin + gold bangle + its outline) from the edit, over the armless plate"""
    E = cv2.imread(edit) if edit != 'K' else K.copy()
    P = cv2.imread(plate)
    zone = ARM_ZONE.copy()
    if not phone:
        zone &= ~PHONE
    if edit == 'K':
        Er, shift = E, 0.0
    else:
        Er, shift = register(E, ~(ARM_ZONE | PHONE))
    hsv = cv2.cvtColor(Er, cv2.COLOR_BGR2HSV)
    skin = (hsv[..., 0] >= 6) & (hsv[..., 0] <= 34) & (hsv[..., 1] >= 70) & (hsv[..., 2] >= 120)
    diff = cv2.GaussianBlur(np.abs(P.astype(float) - Er.astype(float)).mean(2), (0, 0), 1.5)
    core = skin & (diff > 18) & zone
    core = nd.binary_opening(core, iterations=2)
    # the hand's own ink outline (new dark strokes) closes the contour where the hand lies on skin (neck, chest)
    ink = (hsv[..., 2] < 120) & (np.abs(P.astype(int) - Er.astype(int)).max(2) > 50) & zone
    ink &= nd.binary_dilation(core, iterations=40)
    core = nd.binary_closing(core | nd.binary_dilation(ink, iterations=1), iterations=6)
    core = nd.binary_fill_holes(core)
    lab, n = nd.label(core)
    if n:
        sizes = nd.sum(core, lab, range(1, n + 1)); core = np.isin(lab, 1 + np.flatnonzero(sizes > 2500))
    m = nd.binary_dilation(core, iterations=4) & zone  # the arm's skin + its own ink outline, no saree pixels
    if phone:  # both hands at the phone: the right hand overlaps neck and left hand (skin on skin): take the whole box
        hb = (xx >= 330) & (xx < 600) & (yy >= 600) & (yy < 1000) & ~(FACE_ELL & (yy < 745))
        m |= cv2.GaussianBlur(hb.astype(np.float32), (0, 0), 6) > 0.5
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
    m[~zone] = 0
    save(out, Er, m, shift)


def face(edit, out):
    E = cv2.imread(edit)
    head = FACE_ELL & ~EYES & ~MOUTH & ~PHONE
    Er, shift = register(E, head | (yy < 330))
    m = cv2.GaussianBlur((EYES | MOUTH).astype(np.float32), (0, 0), 7)
    m[~nd.binary_dilation(EYES | MOUTH, iterations=6)] = 0
    m[nd.binary_dilation(PHONE, iterations=3)] = 0  # the phone hand stays K's
    save(out, Er, m, shift)


def save(out, Er, m, shift):
    np.savez_compressed(out, img=Er, m=m.astype(np.float16))
    print(out, 'max shift px %.2f' % shift, 'mask px', int((m > 0.01).sum()))


def stack(out, base, *layers):
    P = cv2.imread(base).astype(np.float32)
    for f in layers:
        z = np.load(f); m = z['m'].astype(np.float32)[..., None]
        P = P * (1 - m) + z['img'].astype(np.float32) * m
    o = P.round().clip(0, 255).astype(np.uint8)
    cv2.imwrite(out, o)
    union = np.zeros((H, W), bool)
    for f in layers:
        union |= np.load(f)['m'] > 0
    diff = np.abs(o.astype(int) - cv2.imread(base).astype(int)).max(2)
    print(out, 'changed px outside masks:', int((diff[~union] > 0).sum()))


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'arm':
        arm(sys.argv[2], sys.argv[3], '--phone' in sys.argv)
    elif c == 'arm2':
        arm2(sys.argv[2], sys.argv[3], sys.argv[4], '--phone' in sys.argv)
    elif c == 'face':
        face(sys.argv[2], sys.argv[3])
    else:
        stack(sys.argv[2], sys.argv[3], *sys.argv[4:])
