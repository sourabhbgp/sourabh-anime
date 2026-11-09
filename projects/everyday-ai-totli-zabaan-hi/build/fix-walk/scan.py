"""per frame mean luma and diff to previous, FINAL5 frames in a range"""
import numpy as np, subprocess, sys
P = 'projects/everyday-ai-totli-zabaan-hi'
a, b = int(sys.argv[1]), int(sys.argv[2]); src = sys.argv[3] if len(sys.argv) > 3 else f'{P}/render/film-FINAL5.mp4'
W, H = 270, 480
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a / 30:.4f}', '-i', src, '-frames:v', str(b - a), '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
prev = None
for i, g in enumerate(fr):
    d = np.abs(g - prev).mean() if prev is not None else 0
    print(a + i, f'{(a + i) / 30:.3f}', f'{g.mean():6.1f}', f'{d:6.2f}')
    prev = g
