import subprocess, numpy as np
def ref(nj, src='render/s1s2-J2.mp4'):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'select=eq(n\\,{nj}),scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=bgr24', '-frames:v', '1', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(1920, 1080, 3).astype(np.float32)
