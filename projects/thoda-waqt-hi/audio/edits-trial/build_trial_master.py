"""Build anim/JOIN/thoda-waqt-TRIAL-30fps.mp4 from the HOOK1 master (DIRECTOR-HOOK1-TRIM.md, Trim A + Trim C).
Picture: keep 0-596; 9-frame dissolve wide 597-605 into hands 678-686 (weights (k+1)/10); keep 687-966; keep 1012-end.
Sound: equal-power crossfade 0.2 s centred on the dissolve (A), 0.1 s centred on the hard cut (C)."""
import subprocess, numpy as np, wave, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/../..'
SRC = f'{ROOT}/anim/JOIN/thoda-waqt-HOOK1-30fps.mp4'
OUT = f'{ROOT}/anim/JOIN/thoda-waqt-TRIAL-30fps.mp4'
TMP = sys.argv[1]
W, H = 1080, 1920; FS = W * H * 3 // 2; SR = 48000; FPS = 30
A0, A1, DIS = 597, 678, 9          # dissolve: old 597..605 with old 678..686, new from 606 = old 687
C0, C1 = 967, 1012                 # remove 967..1011
# ---- audio
wav = f'{TMP}/hook1.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '2', '-ar', str(SR), '-c:a', 'pcm_s32le', wav], check=True)
w = wave.open(wav); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int32).astype(np.float64).reshape(-1, 2) / 2**31
def xcut(x, keep_end, resume, d):
    """keep x[:keep_end] , then x[resume:], equal-power crossfade of length d centred on the join (samples)."""
    h = d // 2
    t = (np.arange(d) + 0.5) / d
    fo = np.cos(t * np.pi / 2)[:, None]; fi = np.sin(t * np.pi / 2)[:, None]
    bl = x[keep_end - h:keep_end - h + d] * fo + x[resume - h:resume - h + d] * fi
    return np.concatenate([x[:keep_end - h], bl, x[resume - h + d:]])
# A: join point at the dissolve centre: new 19.9+0.15 = old 20.05 (A side) = old 22.75 (B side)
ja = int(round((A0 + DIS / 2) / FPS * SR)); jb = int(round((A1 + DIS / 2) / FPS * SR))
# C: join at old 967 (A side) = old 1012 (B side). Do C first (later in time) so A's indices stay valid.
y = xcut(x, int(round(C0 / FPS * SR)), int(round(C1 / FPS * SR)), int(0.1 * SR))
y = xcut(y, ja, jb, int(0.2 * SR))
nf = (A0 + DIS) + (C0 - (A1 + DIS)) + (4323 - C1)
y = y[:int(round(nf / FPS * SR))]
wo = wave.open(f'{TMP}/trial.wav', 'w'); wo.setnchannels(2); wo.setsampwidth(4); wo.setframerate(SR)
wo.writeframes((np.clip(y, -1, 1 - 2**-31) * 2**31).astype(np.int32).tobytes()); wo.close()
print('audio', len(y) / SR, 's  frames planned', nf, nf / FPS)
# ---- picture
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', '30',
                        '-i', '-', '-i', f'{TMP}/trial.wav', '-map', '0:v', '-map', '1:a',
                        '-c:v', 'libx264', '-profile:v', 'high', '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', '30',
                        '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
wide = []; n = 0; written = 0
while True:
    b = dec.stdout.read(FS)
    if len(b) < FS: break
    if n < A0: enc.stdin.write(b); written += 1
    elif A0 <= n < A0 + DIS: wide.append(np.frombuffer(b, np.uint8).astype(np.float32))
    elif A1 <= n < A1 + DIS:
        k = n - A1; a = (k + 1) / (DIS + 1)
        f = wide[k] * (1 - a) + np.frombuffer(b, np.uint8).astype(np.float32) * a
        enc.stdin.write(np.clip(np.round(f), 0, 255).astype(np.uint8).tobytes()); written += 1
    elif A1 + DIS <= n < C0 or n >= C1: enc.stdin.write(b); written += 1
    n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print('read', n, 'written', written)
