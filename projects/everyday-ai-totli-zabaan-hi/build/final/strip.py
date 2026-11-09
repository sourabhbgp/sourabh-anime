import sys, cv2, numpy as np
# usage: strip.py video out.png f0 f1 [scale]
v, out, f0, f1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
sc = float(sys.argv[5]) if len(sys.argv) > 5 else 0.2
cap = cv2.VideoCapture(v); cap.set(cv2.CAP_PROP_POS_FRAMES, f0); ims = []
for i in range(f0, f1 + 1):
    ok, im = cap.read()
    if not ok: break
    im = cv2.resize(im, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    cv2.putText(im, str(i), (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2); ims.append(im)
cv2.imwrite(out, np.hstack(ims))
