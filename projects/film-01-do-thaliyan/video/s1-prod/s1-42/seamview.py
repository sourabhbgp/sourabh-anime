import sys, numpy as np, cv2
im = cv2.imread(sys.argv[1]).astype(np.float32)
low = cv2.GaussianBlur(im, (0, 0), 60)
out = np.clip(128 + (im - low) * 8, 0, 255).astype(np.uint8)   # local contrast x8: any plate edge shows as a line
cv2.imwrite(sys.argv[2], cv2.resize(out, (1440, 810), interpolation=cv2.INTER_AREA))
