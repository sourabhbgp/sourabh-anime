"""ENDING4 (2026-11-09): ending3 with the three CTA icons replaced by three text buttons (creator: "no symbols, people can't relate").
Everything else as assemble3.py (same frames, camera, fade, audio = render/fix-ending/film-FINAL5-ending3.wav).
Buttons: rounded pills 520 x 110 (radius 55), stacked and centred: Share, Comment (white, 92 % opacity, text #1f1f1f), Follow (deep rose #d6336c,
white text); SF Pro (/System/Library/Fonts/SFNS.ttf) Bold, 58 px; soft drop shadow. Stack placed ABOVE the window (y 446 to 820): the garden wall
below the window is about 230 px tall, so a 374 px stack there would cover the mother and son in the window or go into the bottom 25 %.
Motion: each appears on the onset of its spoken word (share 43.32, comment 44.42, follow 47.06 s78n seconds): fade in, 12 px rise, scale 0.92 -> 1.0
over 8 frames (ease out); then one press pulse (1.0 -> 0.96 -> 1.0 over 6 frames) while the word is still being said. All stay to the fade.
Run: /Users/sourabh/Desktop/sourabh-anime/lab/draw-test/.venv/bin/python build/fix-ending3/assemble4.py [--still]"""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..')
W, H, FS = 1080, 1920, 1080 * 1920 * 3; OFF = 3569; K = 1200; NL = 1505; NF = NL + OFF + 1; FADE0 = 1470
SRC = f'{P}/render/fix-ending/film-FINAL5-ending2.mp4'; OUT = f'{P}/render/fix-ending/film-FINAL5-ending4.mp4'; WAV = f'{P}/render/fix-ending/film-FINAL5-ending3.wav'
C_OFF = np.array(json.load(open(f'{P}/build/fix-ending/colfit.json'))['M_rgb'][3], np.float32)
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(np.clip(u, 0, 1))
# ---------------- buttons: RGBA at 2x, premultiplied composite
from PIL import Image, ImageDraw, ImageFont
SS = 2; BW_, BH_, GAP = 520, 110, 22; Y_BOTTOM = 820; XC = 540
FONT = ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', 58 * SS); FONT.set_variation_by_name('Bold')
def pill(text, fill, alpha, ink):
    pad = 40; w, h = (BW_ + 2 * pad) * SS, (BH_ + 2 * pad) * SS
    body = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    d.rounded_rectangle([pad * SS, pad * SS, (pad + BW_) * SS - 1, (pad + BH_) * SS - 1], radius=BH_ * SS // 2, fill=fill + (int(round(255 * alpha)),))
    tw = d.textlength(text, font=FONT); asc, desc = FONT.getmetrics(); bb = FONT.getbbox('Hg')
    cy = (pad + BH_ / 2) * SS; ty = cy - (FONT.getbbox('H')[1] + FONT.getbbox('H')[3]) / 2
    txt = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(txt).text(((w - tw) / 2, ty), text, font=FONT, fill=ink + (255,))
    body = Image.alpha_composite(body, txt)
    a = np.asarray(body).astype(np.float32) / 255
    sh = cv2.GaussianBlur((a[..., 3] > 0).astype(np.float32) * np.clip(a[..., 3] * 3, 0, 1), (0, 0), 14 * SS)
    sh = np.roll(sh, 6 * SS, 0) * 0.38
    # premultiplied RGBA of shadow under body
    A = a[..., 3]; rgb = a[..., :3] * A[..., None]
    outA = A + sh * (1 - A); outRGB = rgb                       # shadow is black
    pm = np.dstack([outRGB, outA])
    return cv2.resize(pm, (w // SS, h // SS), interpolation=cv2.INTER_AREA)
BUTTONS = [('Share', pill('Share', (255, 255, 255), 0.92, (31, 31, 31)), 43.32),
           ('Comment', pill('Comment', (255, 255, 255), 0.92, (31, 31, 31)), 44.42),
           ('Follow', pill('Follow', (214, 51, 108), 1.0, (255, 255, 255)), 47.06)]
YCS = [Y_BOTTOM - BH_ / 2 - (2 - i) * (BH_ + GAP) for i in range(3)]
def onset_frame(t): return int(round(t * 30))
eo = lambda p: 1 - (1 - np.clip(p, 0, 1)) ** 3
def comp(img, fr):
    """img float32 RGB 0..255, s78n frame fr"""
    for i, (name, pm, t) in enumerate(BUTTONS):
        k = fr - onset_frame(t)
        if k < 0: continue
        p = min(1.0, (k + 1) / 8); e = float(eo(p)); a = float(sm(p))
        s = 0.92 + 0.08 * e; dy = 12 * (1 - e)
        j = k - 8
        if 0 <= j < 6: s *= 1 - 0.04 * np.sin(np.pi * (j + 1) / 6)
        hh, ww = pm.shape[:2]
        M = np.float32([[s, 0, XC - s * ww / 2], [0, s, YCS[i] + dy - s * hh / 2]])
        q = cv2.warpAffine(pm, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        img = img * (1 - q[..., 3:] * a) + q[..., :3] * 255 * a
    return img
def fade(img, fr):
    if fr < FADE0: return img
    f = float(sm((fr - FADE0 + 1) / (NL + 1 - FADE0))); return (img - C_OFF) * (1 - f) + C_OFF
if '--still' in sys.argv:
    big = cv2.imread(f'{P}/render/fix-ending/pM3/f1469.png')[..., ::-1].astype(np.float32); big = np.clip(comp(big, 1469) + .5, 0, 255).astype(np.uint8)[..., ::-1]
    cv2.imwrite(f'{P}/render/fix-ending/ENDING4-buttons-full.png', big)
    cv2.imwrite(f'{P}/render/fix-ending/ENDING4-buttons-phone360.png', cv2.resize(big, (360, 640), interpolation=cv2.INTER_AREA))
    tiles = []
    for fr in (1300, 1302, 1304, 1307, 1310, 1313, 1335, 1342, 1415, 1421):
        im = cv2.imread(f'{P}/render/fix-ending/pM3/f{fr:04d}.png')[..., ::-1].astype(np.float32); im = fade(comp(im, fr), fr)
        tiles.append(cv2.resize(np.clip(im + .5, 0, 255).astype(np.uint8)[..., ::-1][300:1000], (270, 175), interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'{P}/render/fix-ending/ENDING4-motion-sheet.png', np.vstack([np.hstack(tiles[:5]), np.hstack(tiles[5:])])); sys.exit()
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
