"""Build the scene 10 shoe layers: old adult pair erased (Codex clean floor, old-shoe mask only), scene 8's dusty
child pair (S8-03c-hd) pasted at 0.6 of her sandal length on the same floor spot, light matched per shot.
Out: shoe_<shot>.npz (x0, y0, rgb, alpha) in plate px (1440x2559), and a preview png."""
import numpy as np, cv2
from PIL import Image
import scipy.ndimage as nd
PRJ = "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/"
ART = PRJ + "video/r14m/parts/s10/art/"

# ---- the master patch: S8-03c's pair, matted once
S8 = cv2.imread(PRJ + "video/r14/src-s8/S8-03c-hd.png")
x0, y0, x1, y1 = 290, 1120, 1070, 1530                       # the pair + its floor shadow, S8 plate px
crop = S8[y0:y1, x0:x1].copy()
mask = np.zeros(crop.shape[:2], np.uint8) + cv2.GC_PR_BGD
mask[:, :4] = mask[:, -4:] = mask[:4] = mask[-4:] = cv2.GC_BGD
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(crop, mask, (8, 8, crop.shape[1] - 16, crop.shape[0] - 40), bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
fg = np.isin(mask, (cv2.GC_FGD, cv2.GC_PR_FGD))
fg = nd.binary_fill_holes(nd.binary_opening(fg, iterations=2))
lab, n = nd.label(fg); sizes = nd.sum(fg, lab, range(1, n + 1))
fg = np.isin(lab, 1 + np.where(sizes > 0.05 * sizes.max())[0])
alpha0 = cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 1.2)
ys, xs = np.nonzero(fg)
bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
PATCH, PA = crop[by0:by1, bx0:bx1].astype(np.float32), alpha0[by0:by1, bx0:bx1]
FRONT_LEN = 610.0                                              # the front shoe's toe-to-heel, S8 plate px (measured)
floor_s8 = np.median(crop[~nd.binary_dilation(fg, iterations=25)].reshape(-1, 3), 0)
cv2.imwrite(ART + "shoe-master.png", np.dstack([PATCH, PA * 255]).astype(np.uint8))
print("master patch", PATCH.shape, "floor s8 (BGR)", floor_s8)

SHOTS = {   # plate the shot shows, codex crop box (plate px), sandal length (plate px), contact point (bottom centre)
    "s11": dict(plates=["plates/p3520.png", "plates/p3450.png"], box=(0, 1650, 512, 2162), sandal=145, at=(200, 1955)),
    "s14": dict(plates=["plates/p3800.png", "plates/p3768.png"], box=(0, 1540, 512, 2052), sandal=140, at=(228, 1838)),
    "s17": dict(plates=["plates/p4200.png"], box=(0, 1555, 512, 2067), sandal=118, at=(214, 1857)),
}
if __name__ == "__main__":
    import sys
    for key, S in SHOTS.items():
        bx0, by0, bx1, by1 = S["box"]
        clean = cv2.resize(cv2.imread(ART + f"raw/shoe{key[1:]}.png"), (bx1 - bx0, by1 - by0), interpolation=cv2.INTER_AREA).astype(np.float32)
        old = np.zeros(clean.shape[:2], bool)
        base = None
        for p in S["plates"]:
            pl = cv2.imread(p).astype(np.float32)[by0:by1, bx0:bx1]
            base = pl if base is None else base
            d = cv2.GaussianBlur(np.abs(pl - clean).max(2), (0, 0), 1.5) > 28
            old |= d
        # keep only the blob(s) around the old shoes (contact point region)
        cx, cy = S["at"][0] - bx0, S["at"][1] - by0
        win = np.zeros_like(old); win[cy - 150:cy + 14, cx - 115:cx + 115] = True
        old = nd.binary_opening(old & win, iterations=4)
        old = nd.binary_closing(old, iterations=5)
        old = nd.binary_fill_holes(old)
        lab, n = nd.label(old); sizes = nd.sum(old, lab, range(1, n + 1))
        old = np.isin(lab, 1 + np.where(sizes > 400)[0])
        old = nd.binary_dilation(old, iterations=7)
        a_clean = cv2.GaussianBlur(old.astype(np.float32), (0, 0), 3)
        a_clean[~nd.binary_dilation(old, iterations=6)] = 0
        # light match: floor colour beside the spot in this shot vs S8's floor
        ring = nd.binary_dilation(old, iterations=30) & ~nd.binary_dilation(old, iterations=8)
        floor = np.median(clean[ring].reshape(-1, 3), 0)
        g = floor / floor_s8
        gain = 0.45 * g + 0.55 * g.mean()
        s = 0.62 * S["sandal"] / FRONT_LEN
        pw, ph = max(1, int(round(PATCH.shape[1] * s))), max(1, int(round(PATCH.shape[0] * s)))
        P = cv2.resize(PATCH, (pw, ph), interpolation=cv2.INTER_AREA) * gain * 1.05
        A = cv2.resize(PA, (pw, ph), interpolation=cv2.INTER_AREA)
        px0, py0 = int(cx - pw / 2), int(cy - ph)
        out = clean.copy()
        # contact shadow
        sh = np.zeros(out.shape[:2], np.float32)
        cv2.ellipse(sh, (int(cx), int(cy - ph * 0.08)), (int(pw * 0.55), max(3, int(ph * 0.16))), 0, 0, 360, 1, -1)
        sh = cv2.GaussianBlur(sh, (0, 0), max(2, pw * 0.05)) * 0.45
        out = out * (1 - sh[..., None])
        reg = out[py0:py0 + ph, px0:px0 + pw]
        out[py0:py0 + ph, px0:px0 + pw] = reg * (1 - A[..., None]) + P * A[..., None]
        new = np.zeros(out.shape[:2], np.float32); new[py0:py0 + ph, px0:px0 + pw] = A
        alpha = np.maximum(a_clean, np.maximum(new, cv2.GaussianBlur((sh > 0.02).astype(np.float32), (0, 0), 2)))
        np.savez_compressed(f"shoe_{key}.npz", x0=bx0, y0=by0, rgb=out[..., ::-1], alpha=alpha)
        comp = base * (1 - alpha[..., None]) + out * alpha[..., None]
        prev = np.concatenate([base, comp, np.dstack([alpha * 255] * 3)], 1)
        cv2.imwrite(f"shoeprev_{key}.png", prev.clip(0, 255).astype(np.uint8))
        print(key, "scale", round(s, 4), "patch", pw, ph, "gain", gain.round(2), "old px", int(old.sum()))
