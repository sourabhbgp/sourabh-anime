"""S3-00a (board/chatgpt/s3-keys/S3-00a-raw.png, upscaled x4 to 1404x2496) and S3-00b = same frame, window glass deep blue evening, room a little dimmer, lamp unchanged (local masks, no redraw).
Dial centre and radius in build/fall/clock.json (x3 plate px and board/ekonte px).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_clock.py"""
import os, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 's3'); UP = os.path.join(PRJ, 'build/up'); EK = os.path.join(PRJ, 'board/ekonte')
src = os.path.join(PRJ, 'board/chatgpt/s3-keys/S3-00a-raw.png'); up = os.path.join(T, 'S3-00a-x4.png')
if not os.path.exists(up):
    subprocess.run(['./realesrgan-ncnn-vulkan', '-i', src, '-o', up, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
A = cv2.resize(cv2.imread(up), (1404, 2496), interpolation=cv2.INTER_AREA); k = 1404 / 941.
cv2.imwrite(os.path.join(UP, 'S3-00a.png'), A); cv2.imwrite(os.path.join(EK, 'S3-00a.png'), cv2.resize(A, (468, 832), interpolation=cv2.INTER_AREA))
# dial: the cream disc inside the rim
g = cv2.cvtColor(A, cv2.COLOR_BGR2GRAY); m = (g > 140).astype(np.uint8); ff = np.zeros((A.shape[0] + 2, A.shape[1] + 2), np.uint8)
seed = (int(472 * k), int(1040 * k)); cv2.floodFill(m, ff, seed, 2)
d = (m == 2).astype(np.uint8); cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c0 = max(cs, key=cv2.contourArea)
(cx, cy), (w, h), ang = cv2.fitEllipse(c0); rx, ry = w / 2, h / 2; print('ang', ang)
print(cx, cy, rx, ry)
json.dump(dict(plate='build/up/S3-00a.png', size=[1404, 2496], centre=[round(cx, 1), round(cy, 1)], radius=[round(rx, 1), round(ry, 1)], radius_mean=round((rx + ry) / 2, 1),
               ekonte=dict(size=[468, 832], centre=[round(cx / 3, 1), round(cy / 3, 1)], radius_mean=round((rx + ry) / 6, 1)), note='inner edge of the dial; radius [x, y] of the fitted ellipse'), open(os.path.join(HERE, 'clock.json'), 'w'), indent=1)
# evening: glass polygons (raw px), curtain and frame stay out by colour
gm = np.zeros(A.shape[:2], np.uint8)
for q in ([(0, 0), (91, 0), (91, 614), (0, 614)], [(184, 0), (296, 0), (296, 300), (282, 600), (274, 625), (184, 625)]): cv2.fillPoly(gm, [np.int32(np.float32(q) * k)], 1)
# keep the curtain: its cream and red are not in the glass; a line from the curtain's left edge
Lum = cv2.cvtColor(A, cv2.COLOR_BGR2GRAY).astype(np.float32)
top, bot = np.float32([96, 44, 18]), np.float32([120, 62, 26])     # deep blue evening, BGR
yy = np.linspace(0, 1, A.shape[0], dtype=np.float32)[:, None, None]
tree = np.clip((205 - cv2.GaussianBlur(Lum, (0, 0), 3)) / 60, 0, 1)[..., None]
sky = (top * (1 - yy * 2.2).clip(0, 1) + bot * (yy * 2.2).clip(0, 1)) * np.ones_like(A, np.float32)
eve = sky * (1 - tree) + np.float32([48, 34, 18]) * tree
B = A.astype(np.float32)
# room dimmer, lamp unchanged: soft keep around the shade and stand
keep = np.zeros(A.shape[:2], np.float32); cv2.fillPoly(keep, [np.int32(np.float32([(800, 48), (941, 30), (941, 1185), (745, 1185), (745, 1040), (880, 1030), (895, 605), (640, 590)]) * k)], 1)
keep = cv2.GaussianBlur(keep, (0, 0), 8)
glow = cv2.GaussianBlur(keep, (0, 0), 160); glow = glow / glow.max()
dim = (.76 + .24 * np.maximum(keep, glow * .85))[..., None]
B = B * dim * np.float32([1.0, .97, .96]) ** (1 - keep[..., None])
al = cv2.GaussianBlur(gm.astype(np.float32), (0, 0), 2)[..., None]
B = B * (1 - al) + eve * al
Bu = np.clip(B + .5, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(UP, 'S3-00b.png'), Bu); cv2.imwrite(os.path.join(EK, 'S3-00b.png'), cv2.resize(Bu, (468, 832), interpolation=cv2.INTER_AREA))
