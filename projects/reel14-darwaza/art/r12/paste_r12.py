"""paste_r12.py <plate.png> <raw.png> <out.png> x0,y0,x1,y1[+x0,y0,x1,y1...] [--thr 18] [--grow 14] [--feather 10] [--heat heat.png]

Paste back ONLY the changed region of a Codex in-place edit onto its locked plate.
1. raw resized to the plate size, registered to the plate by ECC (affine) on everything OUTSIDE the box.
2. colour matched to the plate (per-channel linear fit on box pixels that did not change).
3. one mask: |raw - plate| > thr inside the box, closed, holes filled, grown, feathered, clipped to the box
   (the box edge itself is feathered too, so nothing outside the box can change).
4. out = plate outside the mask, raw inside. Prints the ECC residual shift (px) and the max diff outside the box.
Run with .venv-parler/bin/python (OpenCV)."""
import sys
import numpy as np
import cv2


def arg(name, default):
    return float(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def ecc(P, R, valid, mode=cv2.MOTION_AFFINE):
    g = lambda a: cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    w = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    _, w = cv2.findTransformECC(g(P), g(R), w, mode, crit, valid.astype(np.uint8), 5)
    return w


def main():
    plate, raw, out, box = sys.argv[1:5]
    boxes = [tuple(map(int, b.split(','))) for b in box.split('+')]
    x0, y0, x1, y1 = boxes[0]
    thr, grow, feather = arg('--thr', 18), int(arg('--grow', 14)), int(arg('--feather', 10))
    P = cv2.cvtColor(cv2.imread(plate), cv2.COLOR_BGR2RGB)
    H, W = P.shape[:2]
    R = cv2.cvtColor(cv2.imread(raw), cv2.COLOR_BGR2RGB)
    R = cv2.resize(R, (W, H), interpolation=cv2.INTER_LANCZOS4)
    inbox = np.zeros((H, W), bool)
    for a0, b0, a1, b1 in boxes:
        inbox[b0:b1, a0:a1] = True
    valid = ~inbox
    b = 12
    valid[:b] = valid[-b:] = False
    valid[:, :b] = valid[:, -b:] = False
    w = ecc(P, R, valid)
    Rw = cv2.warpAffine(R, w, (W, H), flags=cv2.INTER_LANCZOS4 + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    w2 = ecc(P, Rw, valid, cv2.MOTION_TRANSLATION)
    resid = float(np.hypot(w2[0, 2], w2[1, 2]))
    # colour match on unchanged pixels inside the box
    d0 = np.abs(Rw.astype(np.float32) - P.astype(np.float32)).max(2)
    same = inbox & (cv2.GaussianBlur(d0, (0, 0), 3) < thr)
    Rc = Rw.astype(np.float32)
    if same.sum() > 500:
        for c in range(3):
            a, k = np.polyfit(Rc[..., c][same], P[..., c][same].astype(np.float32), 1)
            Rc[..., c] = Rc[..., c] * a + k
    Rc = np.clip(Rc, 0, 255)
    d = cv2.GaussianBlur(np.abs(Rc - P.astype(np.float32)).max(2), (0, 0), 2)
    m = ((d > thr) & inbox).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cs = [c for c in cs if cv2.contourArea(c) > 150]
    m = np.zeros_like(m)
    cv2.drawContours(m, cs, -1, 255, -1)
    if grow:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1,) * 2))
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), feather)
    # feathered box edge: never anything outside the box
    e = 2 * feather
    er = cv2.erode(inbox.astype(np.uint8), np.ones((2 * e + 1, 2 * e + 1), np.uint8))
    bx = cv2.GaussianBlur(er.astype(np.float32), (0, 0), feather) * inbox
    mf = np.minimum(mf, bx)[..., None]
    O = P.astype(np.float32) * (1 - mf) + Rc * mf
    O = np.clip(np.round(O), 0, 255).astype(np.uint8)
    outside = np.abs(O.astype(int) - P.astype(int))[~inbox].max()
    tmp = out[:-4] + '.tmp.png'
    cv2.imwrite(tmp, cv2.cvtColor(O, cv2.COLOR_RGB2BGR))
    import os
    os.replace(tmp, out)
    if '--heat' in sys.argv:
        hp = sys.argv[sys.argv.index('--heat') + 1]
        heat = (P * 0.5).astype(np.uint8)
        heat[..., 0] = np.maximum(heat[..., 0], (mf[..., 0] * 255).astype(np.uint8))
        cv2.rectangle(heat, (x0, y0), (x1, y1), (0, 255, 0), 2)
        cv2.imwrite(hp, cv2.cvtColor(heat, cv2.COLOR_RGB2BGR))
    print(f'{out}: ecc residual {resid:.2f} px, mask area {int((mf > .5).sum())} px, max diff outside box {outside}')


if __name__ == '__main__':
    main()
