"""Person silhouettes (GrabCut) for the face boxes of setups G and H, used to build tight paste masks
(head, hair, neck: the room stays the base plate). Run with an OpenCV python."""
import numpy as np, cv2

def grab(img, k):
    n = img.shape[0]
    m = np.full((n, n), cv2.GC_PR_BGD, np.uint8)
    if k == "G":
        cv2.ellipse(m, (290, 390), (285, 335), 0, 0, 360, int(cv2.GC_PR_FGD), -1)    # head + hair
        cv2.rectangle(m, (60, 560), (560, 839), int(cv2.GC_PR_FGD), -1)               # neck + dress top
        cv2.ellipse(m, (300, 430), (130, 170), 0, 0, 360, int(cv2.GC_FGD), -1)         # face
        cv2.rectangle(m, (200, 700), (450, 839), int(cv2.GC_FGD), -1)
        m[:25] = cv2.GC_BGD; m[:, 700:][m[:, 700:] != cv2.GC_FGD] = cv2.GC_BGD
    else:
        cv2.ellipse(m, (400, 470), (360, 400), 0, 0, 360, int(cv2.GC_PR_FGD), -1)
        cv2.ellipse(m, (440, 520), (150, 200), 0, 0, 360, int(cv2.GC_FGD), -1)
        cv2.rectangle(m, (330, 760), (560, 890), int(cv2.GC_FGD), -1)
        m[:40] = cv2.GC_BGD; m[:, 840:][m[:, 840:] != cv2.GC_FGD] = cv2.GC_BGD
    bg = np.zeros((1, 65), np.float64); fg = np.zeros((1, 65), np.float64)
    cv2.grabCut(img, m, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    s = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    # keep the biggest component, fill holes
    nl, lab, st, _ = cv2.connectedComponentsWithStats(s)
    if nl > 1:
        big = 1 + int(np.argmax(st[1:, 4])); s = np.where(lab == big, 255, 0).astype(np.uint8)
    ff = s.copy(); h, w = s.shape; tmp = np.zeros((h + 2, w + 2), np.uint8); cv2.floodFill(ff, tmp, (0, 0), 255)
    s = s | (255 - ff)
    return s
