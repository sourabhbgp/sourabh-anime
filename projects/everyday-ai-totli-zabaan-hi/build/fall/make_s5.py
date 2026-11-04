"""Scene 5 frames: raw ChatGPT image -> board/ekonte/N5-*.png (1024x1536, a light gamma lift where the raw is under the plan's luma)
and build/up/N5-*.png (Real-ESRGAN x4 scaled to x2, 2048x3072: crop numbers of DIRECTOR-S5 section 7 times 2).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/make_s5.py N5-01a [more ids]"""
import os, sys, json, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); T = os.path.join(HERE, 's5'); os.makedirs(T, exist_ok=True)
F = json.load(open(os.path.join(HERE, 's5.json')))
for fid in sys.argv[1:] or F:
    c = F[fid]; im = cv2.imread(os.path.join(PRJ, 'board/chatgpt/s5-keys', c['raw']))
    g = c.get('gamma', 1.0)
    if g != 1.0: im = cv2.LUT(im, (np.linspace(0, 1, 256) ** g * 255 + .5).astype(np.uint8))
    e = os.path.join(PRJ, 'board/ekonte', fid + '.png'); cv2.imwrite(e, im)
    x4 = os.path.join(T, fid + '-x4.png')
    subprocess.run(['./realesrgan-ncnn-vulkan', '-i', e, '-o', x4, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    u = cv2.imread(x4); H, W = im.shape[:2]
    cv2.imwrite(os.path.join(PRJ, 'build/up', fid + '.png'), cv2.resize(u, (W * 2, H * 2), interpolation=cv2.INTER_AREA)); os.remove(x4)
    l = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); print(fid, im.shape[1], im.shape[0], 'p5', np.percentile(l, 5), 'median', np.median(l))
