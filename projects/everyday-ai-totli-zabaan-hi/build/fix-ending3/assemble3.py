"""ENDING3 (2026-11-09): film-FINAL5-ending2.mp4 (keeps the blink) with the end extended for the v4 CTA narrator and three CTA icons.
Frames 0..4768 (s78n < 1200): ending2 decoded, passed through. Frames 4769..5074 (s78n 1200..1505): render/fix-ending/pM3 (render_m3.py: the approved
camera to 1200, then the same deceleration easing into a very slow drift, 0.04 % zoom per frame, never a stop; v = 1 on the last frame),
CTA icons composited, then the fade to black (as render_m: smoothstep over 36 frames, s78n 1470..1505, black on the last), applied in output RGB
exactly as render_m's raw-space fade ((rgb - c) * (1 - f) + c, c = colfit offset).
Icons (ours, drawn here): white line icons, paper plane (share), speech bubble (comment), person with a plus (follow), one row at y 1310
(below the window, above the bottom 25 %), x 305 / 500 / 695 (clear of Instagram's right-edge buttons); each fades in and scales 0.85 -> 1.0 over 8
frames from the onset of its spoken word (narrator stem energy: share 43.32, comment 44.42, follow 47.06 s78n seconds), soft shadow; stay to the fade.
Audio: render/fix-ending/film-FINAL5-ending3.wav (ending3_audio.py), AAC 256k. One libx264 crf 14 yuv420p encode (as before).
Run: /Users/sourabh/Desktop/sourabh-anime/lab/draw-test/.venv/bin/python build/fix-ending3/assemble3.py [--icons-only-sheet]"""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..')
W, H, FS = 1080, 1920, 1080 * 1920 * 3; OFF = 3569; K = 1200; NL = 1505; NF = NL + OFF + 1; FADE0 = 1470
SRC = f'{P}/render/fix-ending/film-FINAL5-ending2.mp4'; OUT = f'{P}/render/fix-ending/film-FINAL5-ending3.mp4'; WAV = f'{P}/render/fix-ending/film-FINAL5-ending3.wav'
C_OFF = np.array(json.load(open(f'{P}/build/fix-ending/colfit.json'))['M_rgb'][3], np.float32)
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
# ---------------- icons: filled shape masks at 4x, outlined by erosion (round joins), strokes drawn round
SS = 4; BOX = 136; ST = 13                                # icon box and stroke at 1x
def u(x): return int(round(x / 100 * BOX * SS))
def outline(fill):
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ST * SS + 1, 2 * ST * SS + 1))
    return np.clip(fill.astype(np.int16) - cv2.erode(fill, k).astype(np.int16), 0, 255).astype(np.uint8)
def canvas(): return np.zeros((BOX * SS + 2 * ST * SS, BOX * SS + 2 * ST * SS), np.uint8)
def sh(pts): return (np.array(pts, np.float32) / 100 * BOX * SS + ST * SS).astype(np.int32)
def line(m, a, b): cv2.line(m, tuple(sh([a])[0]), tuple(sh([b])[0]), 255, ST * SS, cv2.LINE_AA)
def plane():
    f = canvas(); cv2.fillPoly(f, [sh([(6, 46), (94, 8), (62, 94), (46, 56)])], 255, cv2.LINE_AA)
    m = outline(f); line(m, (46, 56), (94, 8)); return m
def bubble():
    f = canvas(); o = ST * SS
    cv2.ellipse(f, (u(50) + o, u(44) + o), (u(44), u(36)), 0, 0, 360, 255, -1, cv2.LINE_AA)
    cv2.fillPoly(f, [sh([(18, 62), (8, 94), (40, 78)])], 255, cv2.LINE_AA); return outline(f)
def person():
    o = ST * SS; f1 = canvas(); cv2.circle(f1, (u(38) + o, u(30) + o), u(19), 255, -1, cv2.LINE_AA)
    f2 = canvas(); cv2.ellipse(f2, (u(38) + o, u(98) + o), (u(36), u(36)), 0, 180, 360, 255, -1, cv2.LINE_AA); f2[u(96) + o:] = 0
    m = np.maximum(outline(f1), outline(f2)); line(m, (70, 46), (98, 46)); line(m, (84, 32), (84, 60)); return m
ICONS = [('share', plane(), 305, 43.32), ('comment', bubble(), 500, 44.42), ('follow', person(), 695, 47.06)]
YC = 1310
def onset_frame(t): return int(round(t * 30))
def comp(img, fr):
    """img float32 RGB 0..255, s78n frame fr"""
    for name, m4, xc, t in ICONS:
        k = fr - onset_frame(t)
        if k < 0: continue
        p = min(1.0, (k + 1) / 8); a = float(sm(p)); s = 0.85 + 0.15 * (1 - (1 - p) ** 3)
        sz = int(round(m4.shape[1] / SS * s)); m = cv2.resize(m4, (sz, sz), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        pad = 50; A = np.zeros((sz + 2 * pad, sz + 2 * pad), np.float32); A[pad:pad + sz, pad:pad + sz] = m
        sh1 = np.clip(np.roll(cv2.GaussianBlur(A, (0, 0), 12), 5, 0) * 1.6, 0, 1) * 0.55; sh2 = np.clip(np.roll(cv2.GaussianBlur(A, (0, 0), 3), 2, 0) * 1.5, 0, 1) * 0.6
        shadow = 1 - (1 - sh1) * (1 - sh2)
        x0 = xc - (sz + 2 * pad) // 2; y0 = YC - (sz + 2 * pad) // 2
        reg = img[y0:y0 + A.shape[0], x0:x0 + A.shape[1]]
        reg *= (1 - shadow * a)[..., None]
        reg += (255 - reg) * (A * a)[..., None]
    return img
def fade(img, fr):
    if fr < FADE0: return img
    f = float(sm((fr - FADE0 + 1) / (NL + 1 - FADE0))); return (img - C_OFF) * (1 - f) + C_OFF
if '--icons-only-sheet' in sys.argv:
    tiles = []
    for fr in (1299, 1300, 1302, 1304, 1307, 1340, 1413, 1419, 1469, 1490):
        im = cv2.imread(f'{P}/render/fix-ending/pM3/f{fr:04d}.png')[..., ::-1].astype(np.float32); im = fade(comp(im, fr), fr)
        tiles.append(cv2.resize(np.clip(im + .5, 0, 255).astype(np.uint8)[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'{P}/render/fix-ending/ENDING3-icons-sheet.png', np.vstack([np.hstack(tiles[:5]), np.hstack(tiles[5:])]))
    big = cv2.imread(f'{P}/render/fix-ending/pM3/f1469.png')[..., ::-1].astype(np.float32); big = comp(big, 1469)
    cv2.imwrite(f'{P}/render/fix-ending/ENDING3-icons-full.png', np.clip(big + .5, 0, 255).astype(np.uint8)[..., ::-1]); sys.exit()
enc_args = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p']
tmp = OUT.replace('.mp4', '-v.tmp.mp4')
e1 = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-'] + enc_args + [tmp], stdin=subprocess.PIPE)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=FS * 2)
for n in range(NF):
    fr = n - OFF
    if fr < K:
        b = dec.stdout.read(FS); assert len(b) == FS, n; e1.stdin.write(b); continue
    im = cv2.imread(f'{P}/render/fix-ending/pM3/f{fr:04d}.png'); assert im is not None, fr
    img = fade(comp(im[..., ::-1].astype(np.float32), fr), fr)
    e1.stdin.write(np.clip(img + .5, 0, 255).astype(np.uint8).tobytes())
dec.kill(); e1.stdin.close(); e1.wait()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', WAV, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT], check=True)
os.remove(tmp); print('wrote', OUT, NF, 'frames')
