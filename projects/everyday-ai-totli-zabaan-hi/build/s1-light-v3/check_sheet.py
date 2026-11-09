"""Gridded side-by-side crops of face states at full size x2 (check/<angle>.png)."""
import sys, cv2, numpy as np
H = __import__("os").path.dirname(__import__("os").path.abspath(__file__))
def sheet(names, box, out, s=2):
    x0, y0, x1, y1 = box; t = []
    for n in names:
        a = cv2.imread(f"{H}/plates/{n}.png")[y0:y1, x0:x1]; a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)
        cv2.putText(a, n, (6, 22), 0, 0.7, (0, 0, 255), 2); t.append(a)
    rows = [np.hstack(t[i:i + 4] + [np.zeros_like(t[0])] * (4 - len(t[i:i + 4]))) for i in range(0, len(t), 4)]
    cv2.imwrite(f"{H}/check/{out}.png", np.vstack(rows))
if __name__ == "__main__":
    sheet(["D-base", "D-closed", "D-hurt"], (200, 440, 470, 720), "D")
    sheet(["P-base", "P-down", "P-closed", "P-mid", "P-ai", "P-drain"], (130, 440, 330, 640), "P", 3)
    sheet(["P-base", "P-lift"], (430, 960, 740, 1240), "Phand", 2)
    sheet(["H-base", "H-flinch", "H-closed"], (230, 460, 640, 840), "H", 1.5)
    sheet(["Q-base", "Q-mid", "Q-closed", "Q-sad"], (130, 440, 330, 640), "Q", 3)
    sheet(["Q-base", "Q-lift"], (300, 880, 740, 1280), "Qhand", 1.5)
    sheet(["H-base", "H-shrug", "H-shrug-half"], (0, 500, 941, 1400), "Hbody", 0.8)
    sheet(["T-base", "T-closed", "T-sad", "T-lift"], (250, 240, 450, 400), "T", 3)
    sheet(["T-base", "T-lift"], (520, 680, 760, 920), "Thand", 2)
