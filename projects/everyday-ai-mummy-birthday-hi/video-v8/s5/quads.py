# Screen quads (panel hd pixels) for the game screen on each his-room panel, and the CSS matrix3d that maps a
# GW x GH div onto each quad (the alpha screen mask then clips it, so the quad may overshoot the visible screen).
import numpy as np
GW, GH = 1600, 1200
Q = {  # TL, TR, BR, BL
    "ots":    [(712, 1018), (1348, 1007), (1336, 1596), (700, 1540)],
    "hand":   [(897, 172), (1800, 20), (1800, 1400), (852, 1226)],
    "angry":  [(1386, 950), (1760, 925), (1760, 1385), (1380, 1352)],
    "glance": [(1388, 1028), (1760, 1005), (1760, 1405), (1380, 1370)],
    "plate":  [(1376, 821), (1720, 800), (1720, 1195), (1358, 1170)],
    "door":   [(1043, 1282), (1335, 1278), (1335, 1472), (1045, 1470)],
}
def h(dst):
    src = [(0, 0), (GW, 0), (GW, GH), (0, GH)]
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    _, _, V = np.linalg.svd(np.array(A, float)); H = V[-1].reshape(3, 3); H /= H[2, 2]
    m = [H[0,0], H[1,0], 0, H[2,0], H[0,1], H[1,1], 0, H[2,1], 0, 0, 1, 0, H[0,2], H[1,2], 0, H[2,2]]
    return "matrix3d(" + ",".join(f"{x:.8g}" for x in m) + ")"
for k, q in Q.items(): print(k, h(q))
