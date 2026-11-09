"""ENDING2 (2026-11-09): FINAL5 with the ending pull-back replaced (as assemble.py) plus the blink (blink.py: FINAL5 4570..4573,
her eyes half / closed / closed / half, ending on the dissolve out of her close at 4574).
From assemble.py:
FINAL5 frames 4662..4978 (= s78n 1093..1409) <- render/fix-ending/<frames dir>/f1093..f1409.png (render_m.py, already in FINAL5's decoded
RGB). Every other frame is FINAL5 decoded (ffmpeg default rgb24) and passed through; one libx264 crf 14 yuv420p encode (as make_final5),
FINAL5's audio stream copied unchanged. Also writes the replaced stretch alone (317 frames).
Run: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/fix-ending/assemble.py [frames dir name]"""
import os, sys, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f'{HERE}/../..')
FR = f'{P}/render/fix-ending/' + (sys.argv[1] if len(sys.argv) > 1 else 'frames')
W, H, FS = 1080, 1920, 1080 * 1920 * 3; OFF = 3569; A, B, NF = 4662, 4978, 4979
SRC = f'{P}/render/film-FINAL5.mp4'; OUT = f'{P}/render/fix-ending/film-FINAL5-ending2.mp4'; SEG = f'{P}/render/fix-ending/ending2-segment.tmp.mp4'
BLINK = {n: f'{HERE}/blink/f{n}.png' for n in range(4570, 4574)}
enc_args = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p']
def enc(path): return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-'] + enc_args + [path], stdin=subprocess.PIPE)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=FS * 2)
tmp = OUT.replace('.mp4', '-v.mp4'); e1 = enc(tmp); e2 = enc(SEG)
for n in range(NF):
    b = dec.stdout.read(FS); assert len(b) == FS, n
    if n in BLINK:
        im = cv2.imread(BLINK[n]); b = np.ascontiguousarray(im[..., ::-1]).tobytes()
    if A <= n <= B:
        im = cv2.imread(f'{FR}/f{n - OFF:04d}.png'); assert im is not None and im.shape == (H, W, 3), n
        b = np.ascontiguousarray(im[..., ::-1]).tobytes(); e2.stdin.write(b)
    e1.stdin.write(b)
assert len(dec.stdout.read(FS)) == 0
for e in (e1, e2): e.stdin.close(); e.wait()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', SRC, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', OUT], check=True)
os.remove(tmp); os.remove(SEG); print('wrote', OUT)
