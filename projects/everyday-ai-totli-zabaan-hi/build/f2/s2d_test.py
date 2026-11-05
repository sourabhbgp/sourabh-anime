import sys, subprocess, numpy as np, cv2
sys.path.insert(0, 'build/f2'); import s2d
for nj in (1136, 1180, 1220, 1250, 1285):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'render/s1s2-J2.mp4', '-vf', f'select=eq(n\\,{nj}),scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=bgr24', '-frames:v', '1', '-f', 'rawvideo', '-'], capture_output=True).stdout
    ref = np.frombuffer(p, np.uint8).reshape(1920, 1080, 3).astype(np.float32)
    r = []
    for dt in (-1, 0, 1):
        f = s2d.frame(nj + dt, s2d.OLD).astype(np.float32); r.append(round(10 * np.log10(255 ** 2 / ((f - ref) ** 2).mean()), 2))
    print(nj, r)
