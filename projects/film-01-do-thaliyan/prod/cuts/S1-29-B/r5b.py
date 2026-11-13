"""S1-29-B round 5, step 2: the crack drawings (first pull) from key A itself. Image 1's top row failed (the model
widened all three gaps to about 35 to 40%). Here: leaf states K1 16%, K2 25%, K3 33% (warps of L3, one light; r5lib.warp) and in each
gap key A's own gap content (her hair, shoulder, sleeve, arm and fist on the ring, as built in round 4) slid left with
the free edge, the leaf under the fist, the jamb in front. Same drawing as A, so face, print and size hold.
Writes /tmp/s1lib/s29b/r5/code-K*.png, patch-K*.npy (the arm layer: gap content + fist, alpha = the slid gap) and the 16:9 3-cell polish template. Run: prod/lib/py prod/cuts/S1-29-B/r5b.py"""
import sys, json; sys.path.insert(0, 'prod/lib'); sys.path.insert(0, 'prod/cuts/S1-29-B'); import s1lib as L, numpy as np
from PIL import Image
from r1a import DR, T, D, A
from r5lib import warp, edges, leaf, SHUT, HINGE, R4, R5
F = np.load(R4 + 'base-full.npy'); Fd = F[DR[1]:DR[3], DR[0]:DR[2]]
cA = L.load(R4 + 'comp-A.png'); pA = np.load(R4 + 'patch-A.npy')[..., 3] / 255; l3 = leaf('L3'); e3 = edges(l3)[0]
src = ((l3[..., 3] < 128) | (pA > 0.5)).astype(np.float32); src[:, :int(SHUT)] = 0; src[:, 345:] = 0   # gap left of the edge + the fist on the ring only (not the hinge-side slit)
CW, CH = 557, 838; S = Image.new('RGB', (1672, 941), 'white')
for i, (k, s, fr) in enumerate((('K1', 'L3', 0.16), ('K2', 'L3', 0.25), ('K3', 'L3', 0.33))):
    lf = warp(s, fr); Image.fromarray(np.clip(lf, 0, 255).astype(np.uint8), 'RGBA').save(A + 'leaf-%s.png' % k)
    dx = int(round(np.nanmedian(edges(lf)[0]) - np.nanmedian(e3)))
    X = Fd * (1 - lf[..., 3:] / 255) + lf[..., :3] * lf[..., 3:] / 255      # base + new leaf
    sh = np.roll(cA, dx, 1); m = np.roll(src, dx, 1); m[:, m.shape[1] + dx:] = 0
    m[:, :int(SHUT)] = 0; m = m[..., None]
    X = X * (1 - m) + sh * m
    X[:, :int(SHUT)] = Fd[:, :int(SHUT)]                                     # door frame in front
    L.save(X, R5 + 'code-%s.png' % k); np.save(R5 + 'patch-%s.npy' % k, np.dstack([X, m[..., 0] * 255]).astype(np.float32))
    print(k, 'edge %.0f shift %d' % (np.nanmedian(edges(lf)[0]), dx))
    c = Image.fromarray(np.clip(X[6:930, 40:656], 0, 255).astype(np.uint8)).resize((CW, int(CW * 924 / 616)), Image.LANCZOS)
    S.paste(c, (i * 558 - (1 if i == 2 else 0), 51 - (c.height - 838) // 2))
if '--template' in sys.argv: S.save(D + 'sheetR5b-template.png')   # the template sent for image 2 (rejected); not rewritten by default
for k, (s, fr) in (('N5', ('L5', 0.636)), ('L7', ('L6', 0.93))):   # the other new leaf states, same warp; N5 edge 422 = the model's own edge, so its fist sits on our ring
    Image.fromarray(np.clip(warp(s, fr), 0, 255).astype(np.uint8), 'RGBA').save(A + 'leaf-%s.png' % k)
