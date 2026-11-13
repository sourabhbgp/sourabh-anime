"""S1-28 round 1, step a: the 4x4 sprite-sheet template (GIF approach guide). Every cell = the key's action region
(key crop px 360..1170 x 60..600, 3:2), thin white lines between cells."""
import sys, numpy as np, cv2; sys.path.insert(0, 'prod/lib'); import s1lib as L
D = 'prod/cuts/S1-28/'; K = L.load(D + 'woman-key-raw.png')
R = K[60:600, 360:1170]; cw, ch, g = 380, 253, 4
S = np.full((4 * ch + 3 * g, 4 * cw + 3 * g, 3), 255.0, np.float32); c = cv2.resize(R, (cw, ch), interpolation=cv2.INTER_AREA)
for i in range(4):
    for j in range(4): S[i * (ch + g):i * (ch + g) + ch, j * (cw + g):j * (cw + g) + cw] = c
L.save(S, D + 'pump-sheet-template.png'); print(S.shape)
