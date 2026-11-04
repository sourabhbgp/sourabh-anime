"""Scene 4 raw -> working frames. Each raw (941x1672, 9:16) goes through Real-ESRGAN x4, down to 1404x2496 (build/up) and 468x832 (board/ekonte); a night grade is applied only where the plan asks.
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fall/s4_frames.py R2-C-B=N4-11-C-B [more]"""
import os, sys, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(os.path.dirname(HERE)); K = os.path.join(PRJ, 'board/chatgpt/s4-keys'); T = os.path.join(HERE, 's4'); os.makedirs(T, exist_ok=True)
def up(src, dst):
    s = os.path.join(K, src + '.png'); u = os.path.join(T, src + '-x4.png')
    if not os.path.exists(u): subprocess.run(['./realesrgan-ncnn-vulkan', '-i', s, '-o', u, '-m', 'models', '-n', 'realesr-animevideov3-x4', '-s', '4'], cwd=os.path.expanduser('~/tools/realesrgan'), check=True, capture_output=True)
    im = cv2.imread(u); H, W = im.shape[:2]; k = max(1404 / W, 2496 / H); r = cv2.resize(im, (round(W * k), round(H * k)), interpolation=cv2.INTER_AREA)
    y0 = (r.shape[0] - 2496) // 2; x0 = (r.shape[1] - 1404) // 2; r = r[y0:y0 + 2496, x0:x0 + 1404]
    cv2.imwrite(os.path.join(PRJ, 'build/up', dst + '.png'), r); cv2.imwrite(os.path.join(PRJ, 'board/ekonte', dst + '.png'), cv2.resize(r, (468, 832), interpolation=cv2.INTER_AREA)); return r
if __name__ == '__main__':
    for a in sys.argv[1:]:
        s, d = a.split('='); r = up(s, d); print(d, r.shape)
