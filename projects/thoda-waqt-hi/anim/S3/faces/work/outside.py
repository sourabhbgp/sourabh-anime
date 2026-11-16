import sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
fps = int(sys.argv[1]); sys.argv = [sys.argv[0], "--fps", str(fps)]
import numpy as np
import check_faces as C
B = C.B
bad = 0
n_all = 0
for name, (t0, t1, plate, key) in C.WIN.items():
    for n in range(int(np.ceil(t0 * fps)), int(np.floor(t1 * fps)) + 1):
        t = n / fps
        on = B.frame(t).astype(int)
        B.render_shot = C._orig_render_shot
        off = B.frame(t).astype(int)
        B.render_shot = C.patched
        d = np.abs(on - off).max(2) > 2
        boxes = [C.out_box(plate, key, t)]
        if name.startswith("cut1000"):
            boxes = [C.out_box("S3-03", "S3-03|him", t), C.out_box("S3-03c", "S3-03c|him", t)]
        if name == "swap2620":
            boxes.append(C.out_box("S3-07b", "S3-07b|him", t))
        if name == "swap3164":
            boxes.append(C.out_box("S3-08b", "S3-08b|him", t))
        if name == "tear":
            import s3_faces as F
            x, y, w, h = F.TEAR_BOX
            s = C.shot_of("S3-10", t); bx = B.box_at(s, t); _, ox, oy, bw, bh = B.plate("S3-10")
            X0, Y0 = ox + bw * bx[0] / 100, oy + bh * bx[1] / 100; sc = B.W / (bw * bx[2] / 100)
            boxes.append([round((x - X0) * sc), round((y - Y0) * sc), round((x + w - X0) * sc), round((y + h - Y0) * sc)])
        m = d.copy()
        for x0, y0, x1, y1 in boxes:
            m[max(0, y0 - 3):y1 + 3, max(0, x0 - 3):x1 + 3] = False
        n_all += 1
        if m.sum():
            bad += 1
            print(name, n, "changed outside the boxes:", int(m.sum()), "px")
print(fps, "fps:", n_all, "frames checked,", bad, "with changes outside the face boxes")
