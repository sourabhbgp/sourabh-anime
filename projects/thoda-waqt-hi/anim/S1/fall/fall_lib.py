"""Fall cut tools (S1-07fall). Run with:
uv run --offline --no-project --with rembg --with onnxruntime --with scipy --with opencv-python-headless \
  --with pillow --with numpy python projects/thoda-waqt-hi/anim/S1/fall/fall_lib.py <cmd> ...

cmds:
  guides                 cut work/guide16.png into 16 cells, register each onto S1-07b, save work/g01..g16.png
  register SRC OUT       register a full image (Codex edit) onto S1-07b by background features, save OUT
  bg                     shared background: S1-07b outside region M, the empty plate (registered) inside M
  comp N SRC             matte the figure in SRC (registered) and paste it on the shared background -> fNN.png
"""
import sys, os
import numpy as np
import cv2
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))  # projects/thoda-waqt-hi
PLATE = os.path.join(ROOT, "board/frames/S1-07b.png")
W = os.path.join(HERE, "work")
# region he moves through (plate px, 941x1672): from above his head to below his knees, gate to window
M_BOX = (140, 360, 590, 1440)


def load(p):
    return cv2.cvtColor(np.asarray(Image.open(p).convert("RGB")), cv2.COLOR_RGB2BGR)


def save(img, p):
    Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).save(p)


def bg_mask(shape, pad=40):
    """mask of background usable for registration: everything except the figure zone"""
    m = np.full(shape[:2], 255, np.uint8)
    x0, y0, x1, y1 = M_BOX
    m[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] = 0
    return m


def register(src, dst, src_mask=None, dst_mask=None):
    """similarity transform (scale, rotation, shift) mapping src onto dst, from ORB on the background"""
    orb = cv2.ORB_create(6000)
    g1 = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    g2 = cv2.cvtColor(dst, cv2.COLOR_BGR2GRAY)
    k1, d1 = orb.detectAndCompute(g1, src_mask)
    k2, d2 = orb.detectAndCompute(g2, dst_mask)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING)
    ms = bf.knnMatch(d1, d2, k=2)
    good = [m for m, n in (p for p in ms if len(p) == 2) if m.distance < 0.75 * n.distance]
    p1 = np.float32([k1[m.queryIdx].pt for m in good])
    p2 = np.float32([k2[m.trainIdx].pt for m in good])
    A, inl = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=3.0)
    s = np.sqrt(A[0, 0] ** 2 + A[1, 0] ** 2)
    print(f"  matches {len(good)} inliers {int(inl.sum())} scale {s:.4f} shift {A[0,2]:.1f},{A[1,2]:.1f}")
    return cv2.warpAffine(src, A, (dst.shape[1], dst.shape[0]), flags=cv2.INTER_LANCZOS4,
                          borderMode=cv2.BORDER_REPLICATE)


def cmd_guides():
    sheet = load(os.path.join(W, "guide16.png"))
    plate = load(PLATE)
    H, Wd = sheet.shape[:2]
    cw, ch = Wd / 4, H / 4
    small_plate = cv2.resize(plate, (int(cw), int(ch)), interpolation=cv2.INTER_AREA)
    for i in range(16):
        x0, y0 = int(round((i % 4) * cw)), int(round((i // 4) * ch))
        cell = sheet[y0 + 2:y0 + int(ch) - 2, x0 + 2:x0 + int(cw) - 2]
        up = cv2.resize(cell, (plate.shape[1], plate.shape[0]), interpolation=cv2.INTER_CUBIC)
        print(f"g{i+1:02d}")
        reg = register(up, plate, bg_mask(up.shape), bg_mask(plate.shape))
        save(reg, os.path.join(W, f"g{i+1:02d}.png"))


def cmd_register(src, out):
    plate = load(PLATE)
    s = load(src)
    if s.shape != plate.shape:
        s = cv2.resize(s, (plate.shape[1], plate.shape[0]), interpolation=cv2.INTER_LANCZOS4)
    save(register(s, plate, bg_mask(s.shape), bg_mask(plate.shape)), out)


def region_alpha(shape, feather=45):
    a = np.zeros(shape[:2], np.float32)
    x0, y0, x1, y1 = M_BOX
    a[y0:y1, x0:x1] = 1
    k = feather * 2 + 1
    return cv2.GaussianBlur(a, (k, k), feather / 2)


def cmd_bg():
    plate = load(PLATE)
    emp = load(os.path.join(W, "empty2.png"))  # clean plate: wall runs to the gate, no pillar
    print("empty plate")
    emp = register(emp, plate, bg_mask(emp.shape), bg_mask(plate.shape))
    a = region_alpha(plate.shape)[..., None]
    bg = (emp * a + plate * (1 - a)).astype(np.uint8)
    save(bg, os.path.join(W, "bg.png"))


def figure_matte(img):
    from rembg import remove, new_session
    global _SESS
    try:
        _SESS
    except NameError:
        _SESS = new_session("isnet-anime")
    rgba = remove(Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), session=_SESS)
    a = np.asarray(rgba)[..., 3].astype(np.float32) / 255
    # keep only inside the move box (generous) and the biggest blob
    box = np.zeros_like(a)
    x0, y0, x1, y1 = M_BOX
    box[y0 - 20:y1 + 20, x0 - 20:x1 + 20] = 1
    a = a * box
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    if n > 1:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((9, 9), np.uint8))
        a = a * keep
    return a


def ground(out, img, a, refl_len=150):
    """soft contact shadow + faint wet reflection under the figure, outside the figure only.
    Lamp is behind him (up left), so the shadow falls toward the camera (down the frame)."""
    H, Wd = a.shape
    solid = a > 0.5
    cols = np.where(solid.any(0))[0]
    ybot = np.full(Wd, -1)
    for x in cols:
        ybot[x] = np.nonzero(solid[:, x])[0].max()
    gmax = ybot.max()
    touch = cols[ybot[cols] > gmax - 90]  # columns whose lowest point is on the road (feet, shins, knees)
    # ground line: lower envelope of the touching columns, interpolated over the figure span, smoothed
    x0, x1 = cols.min(), cols.max()
    xs = np.arange(x0, x1 + 1)
    yg = np.interp(xs, touch, ybot[touch])
    yg = cv2.GaussianBlur(yg.astype(np.float32).reshape(1, -1), (1, 61), 0).ravel()
    yg = np.maximum(yg, np.interp(xs, touch, ybot[touch]) - 3).astype(int)  # never above the real contact
    # contact shadow: the lowest 22 px of each touching column, pushed a little toward the camera, blurred
    c = np.zeros_like(a)
    for x in touch:
        y = ybot[x]
        c[max(0, y - 22):min(H, y + 6), x] = 1
    tight = cv2.GaussianBlur(np.roll(c, 5, 0), (0, 0), 7)
    wide = cv2.GaussianBlur(np.roll(c, 18, 0), (0, 0), 24)
    sh = np.clip(tight * 0.75 + wide * 0.45, 0, 0.6)
    outside = (1 - a)[..., None]
    out = out * (1 - sh[..., None] * outside)
    # reflection: the figure mirrored about the ground line, faint, darker, streaked down, fading
    R = np.zeros_like(img)
    Ra = np.zeros_like(a)
    for d in range(1, refl_len):
        yd = yg + d
        ys_ = yg - d
        ok = (yd < H) & (ys_ >= 0)
        X = xs[ok]
        src_a = a[ys_[ok], X]
        R[yd[ok], X] = img[ys_[ok], X]
        Ra[yd[ok], X] = src_a * 0.40 * np.exp(-d / 80.0)
    R = cv2.GaussianBlur(R, (3, 25), 0)
    Ra = cv2.GaussianBlur(Ra, (3, 25), 0)
    Ra = Ra * (1 - a)
    R = R * 0.55  # the backlit figure reflects dark
    return out * (1 - Ra[..., None]) + R * Ra[..., None]


def cmd_comp(n, src, fit=None):
    """fit = (target_height, bottom_y, centre_x): move and scale the whole figure layer (no warp) to pin it"""
    from scipy.ndimage import binary_fill_holes
    bg = load(os.path.join(W, "bg.png"))
    img = load(src)
    a = figure_matte(img)
    # hard matte (rembg leaves half-transparent legs), holes filled, 1.5 px soft edge
    solid = a > 0.4
    holes = binary_fill_holes(solid) & ~solid
    nh, lab, st, _ = cv2.connectedComponentsWithStats(holes.astype(np.uint8))
    for i in range(1, nh):  # fill only small holes (matte pinholes); big gaps (arm to body) show the plate
        if st[i, cv2.CC_STAT_AREA] < 600:
            solid |= lab == i
    a = solid.astype(np.float32)
    a = cv2.GaussianBlur(a, (5, 5), 1.0)
    if fit:
        th, by, cx = fit
        ys, xs = np.nonzero(a > 0.5)
        h = ys.max() - ys.min()
        s = th / h
        bx = (xs.min() + xs.max()) / 2 if cx is None else cx
        # scale about the figure's bottom centre, then put the bottom at by
        A = np.float32([[s, 0, bx - s * bx], [0, s, by - s * ys.max()]])
        img = cv2.warpAffine(img, A, (img.shape[1], img.shape[0]), flags=cv2.INTER_LANCZOS4)
        a = cv2.warpAffine(a, A, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR)
        print(f"  fit: scale {s:.3f}, bottom {ys.max()} -> {by}")
    sq = os.environ.get("SQUASH")  # impact frame: "sx,sy" whole-figure scale about its bottom centre
    if sq:
        sx, sy = (float(v) for v in sq.split(","))
        ys, xs = np.nonzero(a > 0.5)
        bx, by0 = (xs.min() + xs.max()) / 2, ys.max()
        A = np.float32([[sx, 0, bx - sx * bx], [0, sy, by0 - sy * by0]])
        img = cv2.warpAffine(img, A, (img.shape[1], img.shape[0]), flags=cv2.INTER_LANCZOS4)
        a = cv2.warpAffine(a, A, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR)
        print(f"  squash {sx},{sy} about bottom {by0}")
    Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(W, f"m{int(n):02d}.png"))
    out = img * a[..., None] + bg * (1 - a[..., None])
    out = ground(out.astype(np.float32), img.astype(np.float32), a)
    out = np.clip(out, 0, 255).astype(np.uint8)
    save(out, os.path.join(HERE, f"f{int(n):02d}.png"))
    ys, xs = np.nonzero(a > 0.5)
    print(f"f{int(n):02d}: figure bbox x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()} (feet/knees bottom y {ys.max()})")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "guides":
        cmd_guides()
    elif c == "register":
        cmd_register(sys.argv[2], sys.argv[3])
    elif c == "bg":
        cmd_bg()
    elif c == "comp":
        fit = None
        if len(sys.argv) > 4:  # comp N SRC height,bottom[,cx]
            v = [float(x) for x in sys.argv[4].split(",")]
            fit = (v[0], v[1], v[2] if len(v) > 2 else None)
        cmd_comp(sys.argv[2], sys.argv[3], fit)
