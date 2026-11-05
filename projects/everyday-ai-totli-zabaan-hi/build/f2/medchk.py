import subprocess, numpy as np
w, h = 135, 240; FS = w * h
def rd(p, s, n): 
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'select=between(n\\,{s}\\,{s+n-1}),scale={w}:{h}:flags=area,format=gray', '-vsync', '0', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, h, w).astype(float)
A = rd('render/film-FINAL2.mp4', 1400, 500); B = rd('render/film-UNCUT.mp4', 1542, 500)
p = [10 * np.log10(255 ** 2 / max(((a - b) ** 2).mean(), 1e-9)) for a, b in zip(A, B)]
print(len(A), len(B), round(min(p), 1), [i + 1400 for i, v in enumerate(p) if v < 45][:10])
