"""S3-20a, S3-20b, S3-21a, S3-22a from board/chatgpt/s3-keys/A-panels.png: cut the 2x2, x4 upscale, cover to 1404x2496 (9:16). Same up and ekonte sizes as the other Scene 3 panels."""
import os, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 's3')
g = cv2.imread(os.path.join(PRJ, 'board/chatgpt/s3-keys/A-panels.png')); w = g.min(2) > 235
def runs(fr, L):
    idx = np.where(fr < .93)[0]; out = [[idx[0], idx[0]]]
    for i in idx[1:]:
        if i - out[-1][1] <= 2: out[-1][1] = i
        else: out.append([i, i])
    return [(int(a), int(b)) for a, b in out if b - a > L / 10]
XS = runs(w.mean(0), g.shape[1]); YS = runs(w.mean(1), g.shape[0]); print(g.shape, XS, YS)
for (a, b), row in zip(YS, (('S3-20a', 'S3-20b'), ('S3-21a', 'S3-22a'))):
    for (x, y), n in zip(XS, row):
        c = g[a + 2:b - 1, x + 2:y - 1]; s = os.path.join(T, n + '-cell.png'); u = s[:-4] + '-x4.png'; cv2.imwrite(s, c)
        subprocess.run(['./realesrgan-ncnn-vulkan', '-i', s, '-o', u, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
        im = cv2.imread(u); H, W = im.shape[:2]; k = max(1404 / W, 2496 / H); r = cv2.resize(im, (round(W * k), round(H * k)), interpolation=cv2.INTER_AREA)
        y0 = (r.shape[0] - 2496) // 2; x0 = (r.shape[1] - 1404) // 2; r = r[y0:y0 + 2496, x0:x0 + 1404]
        cv2.imwrite(os.path.join(PRJ, 'build/up', n + '.png'), r); cv2.imwrite(os.path.join(PRJ, 'board/ekonte', n + '.png'), cv2.resize(r, (468, 832), interpolation=cv2.INTER_AREA)); print(n, c.shape, r.shape)
# S3-20a: the cell's mouth came back all but closed; his face is small, so a small open mouth is drawn locally
p = os.path.join(PRJ, 'build/up/S3-20a.png'); a = cv2.imread(p).astype(np.float32); cx, cy = 1104, 720
L = a.copy(); cv2.ellipse(L, (cx, cy), (12, 7), -6, 0, 360, (28, 22, 62), -1, cv2.LINE_AA); cv2.ellipse(L, (cx, cy + 3), (7, 3), -6, 0, 360, (70, 80, 190), -1, cv2.LINE_AA); cv2.ellipse(L, (cx, cy), (12, 7), -6, 0, 360, (20, 25, 50), 2, cv2.LINE_AA)
L = cv2.GaussianBlur(L, (0, 0), .9); m = np.zeros(a.shape[:2], np.float32); cv2.ellipse(m, (cx, cy), (16, 11), -6, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
o = np.clip(a * (1 - m) + L * m + .5, 0, 255).astype(np.uint8); cv2.imwrite(p, o); cv2.imwrite(os.path.join(PRJ, 'board/ekonte/S3-20a.png'), cv2.resize(o, (468, 832), interpolation=cv2.INTER_AREA))
