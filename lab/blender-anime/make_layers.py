"""Cut one painted panel into three rigid depth layers for the Blender multiplane camera.

bg  = the room (walls, door, window, floor behind the bed), with the area behind the bed filled in
mid = bed + character (polygon refined by GrabCut), reaches a little below the bed frame
fg  = the floor strip in front of the bed (below the bed frame line)

Usage: .venv/bin/python make_layers.py <shot>   (shots are defined in SHOTS below)
"""
import sys
import cv2
import numpy as np

SHOTS = {
    # s6a-bed-sad-hd (1440x2555): she lies holding the phone up
    "bed-sad": dict(
        src="src/s6a-bed-sad-hd.png",
        mid_top=[(0, 842), (242, 842), (242, 1028), (250, 1056), (300, 1056), (370, 1072), (420, 1098),
                 (452, 1140), (470, 1198), (540, 1198), (600, 1204), (650, 1224), (700, 1262), (780, 1278),
                 (880, 1280), (960, 1296), (1100, 1303), (1300, 1300), (1440, 1308)],
        frame_line=((0, 2150), (1440, 2338)),
    ),
    # s6a-dark-hd (1440x2595): she lies in the dark, phone face down
    "dark": dict(
        src="src/s6a-dark-hd.png",
        mid_top=[(0, 855), (248, 858), (248, 1060), (270, 1085), (300, 1100), (350, 1115), (420, 1150),
                 (460, 1190), (472, 1210), (520, 1205), (580, 1210), (650, 1240), (700, 1270), (760, 1290),
                 (820, 1290), (900, 1300), (980, 1308), (1100, 1315), (1440, 1312)],
        frame_line=((0, 2155), (1440, 2345)),
    ),
}


def main(name):
    s = SHOTS[name]
    img = cv2.imread(s["src"], cv2.IMREAD_COLOR)
    h, w = img.shape[:2]
    (x0, y0), (x1, y1) = s["frame_line"]

    def line_y(x, off=0):
        return y0 + (y1 - y0) * (x - x0) / (x1 - x0) + off

    # rough mid polygon: traced top edge, down the right side, along the frame line (+80 px overlap), up the left
    poly = list(s["mid_top"]) + [(w, int(line_y(w, 80))), (0, int(line_y(0, 80)))]
    rough = np.zeros((h, w), np.uint8)
    cv2.fillPoly(rough, [np.array(poly, np.int32)], 1)

    # GrabCut on a band around the traced edge only: sure inside / sure outside elsewhere
    gc = np.where(rough > 0, cv2.GC_FGD, cv2.GC_BGD).astype(np.uint8)
    band = cv2.dilate(rough, np.ones((51, 51), np.uint8)) - cv2.erode(rough, np.ones((51, 51), np.uint8))
    gc[(band > 0) & (rough > 0)] = cv2.GC_PR_FGD
    gc[(band > 0) & (rough == 0)] = cv2.GC_PR_BGD
    # image borders and the frame-line area stay as traced (GrabCut only refines the silhouette)
    bgm, fgm = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(img, gc, None, bgm, fgm, 5, cv2.GC_INIT_WITH_MASK)
    mid = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    # keep the largest blob, close pinholes, soft 2 px edge
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mid)
    if n > 1:
        mid = np.where(lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8)
    mid = cv2.morphologyEx(mid, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    mid_a = cv2.GaussianBlur(mid, (5, 5), 0)

    # fg: everything below the frame line, soft 3 px edge
    yy, xx = np.mgrid[0:h, 0:w]
    fg = np.where(yy >= line_y(xx), 255, 0).astype(np.uint8)
    fg_a = cv2.GaussianBlur(fg, (7, 7), 0)

    # bg: fill what mid and fg hide (inpaint at quarter size, smooth; only the edges ever show)
    hole = cv2.dilate(np.maximum(mid, fg), np.ones((15, 15), np.uint8))
    q = 4
    small = cv2.resize(img, (w // q, h // q), interpolation=cv2.INTER_AREA)
    small_hole = cv2.resize(hole, (w // q, h // q), interpolation=cv2.INTER_NEAREST)
    filled = cv2.inpaint(small, small_hole, 12, cv2.INPAINT_TELEA)
    filled = cv2.resize(filled, (w, h), interpolation=cv2.INTER_CUBIC)
    bg = np.where(hole[..., None] > 0, filled, img)

    out = f"layers/{name}"
    cv2.imwrite(f"{out}-bg.png", bg)
    cv2.imwrite(f"{out}-mid.png", np.dstack([img, mid_a]))
    cv2.imwrite(f"{out}-fg.png", np.dstack([img, fg_a]))
    # check sheet: mid on magenta, bg alone
    chk = np.where(mid_a[..., None] > 127, img, np.array([255, 0, 255], np.uint8))
    cv2.imwrite(f"{out}-check-mid.jpg", cv2.resize(chk, (w // 2, h // 2)))
    cv2.imwrite(f"{out}-check-bg.jpg", cv2.resize(bg, (w // 2, h // 2)))
    print("ok", name, w, h)


if __name__ == "__main__":
    main(sys.argv[1])
