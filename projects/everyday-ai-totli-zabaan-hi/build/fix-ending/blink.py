"""Blink before the transition out of her close (S8-09b-tear) into the hands, ending on the cut (2026-11-09, coordinator brief).
FINAL5 4570 half, 4571-4572 closed, 4573 half; 4574 the dissolve to the hands starts (eyes open). Codex in-place edits in blink/.
1) each edit is registered onto the drawing (ECC affine on the face with the eyes masked out), 2) only the eye region (two feathered
ellipses) replaces the drawing, 3) the drawing is registered onto each film frame (ECC affine) and the masked difference (edit - drawing),
mapped through FINAL5's colour chain (colfit linear part), is added to the frame. Nothing outside the eye mask changes.
Out: blink/f<frame>.png (RGB frames for the film), blink/chk_*.png"""
import os, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..'); B = f'{HERE}/blink'
W, H = 1080, 1920
D = cv2.imread(f'{P}/board/chatgpt/s8-final/S8-09b-tear.png').astype(np.float32)
EYES = [((400, 758), (118, 62), -24), ((667, 650), (112, 58), -24)]     # drawing px: centre, half axes, angle
def ell_mask(shape, eyes, grow=1.0, feather=14):
    m = np.zeros(shape[:2], np.float32)
    for c, ax, ang in eyes: cv2.ellipse(m, c, (int(ax[0] * grow), int(ax[1] * grow)), ang, 0, 360, 1, -1)
    return cv2.GaussianBlur(m, (0, 0), feather) if feather else m
def ecc(src, dst, mask, init=None):
    g = lambda im: cv2.GaussianBlur(cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.5)
    w = np.eye(2, 3, dtype=np.float32) if init is None else init.astype(np.float32)
    _, w = cv2.findTransformECC(g(dst), g(src), w, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), (mask > 0.5).astype(np.uint8), 5)
    return w                                                                 # dst(x) ~ src(w x): warp src with WARP_INVERSE_MAP
# 1) register edits on the drawing (face box, eyes out)
face = np.zeros(D.shape[:2], np.float32); face[450:1100, 250:850] = 1; face *= 1 - ell_mask(D.shape, EYES, 1.35, 0)
M = ell_mask(D.shape, EYES)
blinked = {}
for k in ('half', 'closed'):
    E = cv2.imread(f'{B}/S8-09b-eyes-{k}.png').astype(np.float32)
    E = cv2.resize(E, (D.shape[1], D.shape[0]), interpolation=cv2.INTER_CUBIC) if E.shape != D.shape else E
    w = ecc(E, D, face); Er = cv2.warpAffine(E, w, (D.shape[1], D.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    # match the edit's local colour to the drawing around the eyes (ring just outside the mask)
    ring = (ell_mask(D.shape, EYES, 1.45, 0) - ell_mask(D.shape, EYES, 1.0, 0)) > 0.5
    g = (D[ring].mean(0) + 1) / (Er[ring].mean(0) + 1); Er = Er * g
    res = np.abs(Er - D)[face > 0.5].mean(); print(k, 'edit->drawing ECC residual on face (eyes out) %.2f, gain %s' % (res, g.round(3)))
    blinked[k] = D * (1 - M[..., None]) + Er * M[..., None]
    cv2.imwrite(f'{B}/S8-09b-{k}-pasted.png', np.clip(blinked[k], 0, 255).astype(np.uint8))
# 2) film frames
COL = np.array(json.load(open(f'{HERE}/colfit.json'))['M_rgb'], np.float32)
def frame(n):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{P}/render/film-FINAL5.mp4', '-vf', f'select=eq(n\\,{n})', '-vsync', '0', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(H, W, 3).astype(np.float32)
PLAN = {4570: 'half', 4571: 'closed', 4572: 'closed', 4573: 'half'}
def up(im): return cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)      # drawing at frame size (ECC needs equal sizes)
D, M = up(D), up(M); blinked = {k: up(v) for k, v in blinked.items()}; init = None
for n, k in PLAN.items():
    F = frame(n); Fb = F[..., ::-1]
    fm = np.zeros((H, W), np.float32); fm[300:1500, 150:950] = 1
    w = ecc(D, Fb, fm, init)                                               # frame(x) ~ drawing(w x)
    Dw = cv2.warpAffine(D, w, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
    Bw = cv2.warpAffine(blinked[k], w, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP)
    Mw = cv2.warpAffine(M, w, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    diff = (Bw - Dw)[..., ::-1].reshape(-1, 3) @ COL[:3]                  # RGB difference through the film's colour chain
    out = np.clip(F + diff.reshape(H, W, 3) * Mw[..., None], 0, 255)
    # registration quality: drawing (through colfit) vs frame outside the eyes
    Dc = np.clip(Dw[..., ::-1].reshape(-1, 3) @ COL[:3] + COL[3], 0, 255).reshape(H, W, 3)
    ok = (fm > 0) & (Mw < 0.01)
    print(n, k, 'frame vs warped drawing residual %.2f (outside eyes)' % np.abs(Dc - F)[ok].mean(), 'changed px', int((np.abs(out - F).sum(2) > 3).sum()))
    cv2.imwrite(f'{B}/f{n}.png', out[..., ::-1].astype(np.uint8))
