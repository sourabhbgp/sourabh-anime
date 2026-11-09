"""shared bits for the walk fix: plates as make_hf_e6 grades them, a crop renderer that matches the HyperFrames kb layer, FINAL5 frame io"""
import os, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); P = os.path.dirname(B)
FINAL5 = os.path.join(P, 'render/film-FINAL5.mp4')
S5_GAIN, S5_KNEE, S5_SLOPE = np.float32((.97, .87, .79)), 130, .65          # = make_hf_e6.py
def s5_grade(im):
    a = im.astype(np.float32) * S5_GAIN
    return np.clip(np.where(a > S5_KNEE, S5_KNEE + (a - S5_KNEE) * S5_SLOPE, a), 0, 255).astype(np.uint8)
def up_of(p):
    for d in ('up-e1', 'n45-fix', 'up'):
        q = os.path.join(B, d, p + '.png')
        if os.path.exists(q): return q
_cache = {}
def plate(p):
    """graded plate, through the same q95 jpeg the HyperFrames build reads (e = 1 for N5-02, N5-03, N5-08)"""
    if p not in _cache:
        im = s5_grade(cv2.imread(up_of(p)))
        ok, buf = cv2.imencode('.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 95])
        _cache[p] = cv2.imdecode(buf, cv2.IMREAD_COLOR).astype(np.float32)
    return _cache[p]
def render(p, x, y, w, U=2.0, dy_out=0.0, ss=2):
    """crop (x, y, w) in scene px (h = w * 16 / 9) to 1080 x 1920. dy_out: whole image offset in OUTPUT px (the bob), applied
    inside the same single resample. Supersampled ss x then area-averaged: one resample of the plate, no softening step"""
    im = plate(p) if isinstance(p, str) else p
    k = U * w / 1080 / ss                                   # plate px per supersampled px
    ox = U * x + (0.5 * k) - 0.5
    oy = U * (y + (-dy_out) * w / 1080) + (0.5 * k) - 0.5
    M = np.float32([[k, 0, ox], [0, k, oy]])
    o = cv2.warpAffine(im, M, (1080 * ss, 1920 * ss), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    if ss > 1: o = cv2.resize(o, (1080, 1920), interpolation=cv2.INTER_AREA)
    return o
DEC = 'scale=in_range=tv:out_range=pc:in_color_matrix=bt601:flags=bicubic+accurate_rnd+full_chroma_int'   # yuv -> rgb, the exact inverse of ENC
ENC = 'scale=in_range=pc:out_range=tv:out_color_matrix=bt601:flags=bicubic+accurate_rnd+full_chroma_int'   # (ffmpeg's default pair drifts ~1.8 Y levels per round trip)
def read_frames(a, n, src=FINAL5):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'select=between(n\\,{a}\\,{a + n - 1}),{DEC}', '-vsync', '0', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def psnr(a, b):
    m = np.mean((a.astype(np.float32) - b.astype(np.float32)) ** 2); return 10 * np.log10(255 ** 2 / max(m, 1e-9))
