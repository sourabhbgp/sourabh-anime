import sys, subprocess, numpy as np, cv2
p, s, e, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; cols = int(sys.argv[5]) if len(sys.argv) > 5 else 16
w, h = 126, 224
o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'select=between(n\\,{s}\\,{e}),scale={w}:{h}:flags=area,format=bgr24', '-vsync', '0', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = np.frombuffer(o, np.uint8).reshape(-1, h, w, 3).copy()
for i, f in enumerate(F): cv2.putText(f, str(s + i), (3, 14), 0, .45, (0, 255, 255), 1)
rows = [np.hstack(list(F[i:i + cols]) + [np.zeros((h, w, 3), np.uint8)] * (cols - len(F[i:i + cols]))) for i in range(0, len(F), cols)]
cv2.imwrite(out, np.vstack(rows))
