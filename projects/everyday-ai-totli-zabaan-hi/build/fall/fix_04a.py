"""S3-04a: lens blur off the background. The blur cannot be undone by filter alone: the panel is shrunk 8x (blur becomes near-sharp at that size), run through Real-ESRGAN x4 twice (rebuilds hard edges), and that replaces only the background;
hair, phone, hand and shirt stay. Originals: build/fall/pats/S3-04a-*-old.png."""
import os, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 's3')
P = cv2.imread(os.path.join(HERE, 'pats/S3-04a-up-old.png')); H, W = P.shape[:2]
s = os.path.join(T, '04a-small.png'); u = os.path.join(T, '04a-small-x4.png'); cv2.imwrite(s, cv2.resize(P, (W // 8, H // 8), interpolation=cv2.INTER_AREA))
subprocess.run(['./realesrgan-ncnn-vulkan', '-i', s, '-o', u, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
u2 = os.path.join(T, '04a-small-x16.png'); subprocess.run(['./realesrgan-ncnn-vulkan', '-i', u, '-o', u2, '-m', 'models', '-n', 'realesr-animevideov3-x2', '-s', '2'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
S = cv2.resize(cv2.imread(u2), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32); S = np.clip(S + .6 * (S - cv2.GaussianBlur(S, (0, 0), 3)), 0, 255)
# foreground: his hair, shoulder and shirt, the phone, the hand (sharp outlines in the plate)
fg = np.zeros((H, W), np.uint8)
for q in ([(0, 0), (620, 0), (610, 130), (540, 420), (340, 530), (280, 800), (70, 1170), (0, 1190)], [(0, 1410), (210, 1550), (510, 1770), (660, 2100), (740, 2300), (800, 2496), (0, 2496)],
          [(940, 810), (1330, 900), (1270, 1230), (1345, 1240), (1345, 1610), (1190, 2000), (1140, 2496), (750, 2496), (830, 2000), (800, 1720), (690, 1640), (640, 1540), (660, 1370), (720, 1200)]):
    cv2.fillPoly(fg, [np.int32(q)], 1)
a = 1 - cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 3)[..., None]
o = np.clip(P * (1 - a) + S * a + .5, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(PRJ, 'build/up/S3-04a.png'), o); cv2.imwrite(os.path.join(PRJ, 'board/ekonte/S3-04a.png'), cv2.resize(o, (W // 3, H // 3), interpolation=cv2.INTER_AREA))
