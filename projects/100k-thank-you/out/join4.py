"""100K v4 join (v3 with the funny faces A4, A6, A8 and foot3's lighter dust): ten clips, 12-frame dissolves centred on the planned times, 942 frames. Run: ../../.venv-parler/bin/python out/join4.py
Clips carry 8 handle frames each side (A1 no head, A10 no tail). Blended on the decoded planes (gamma coded), linear."""
import subprocess as sp, sys, tempfile
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parents[1]; O = P/'out'
sys.path.insert(0, str(P/'anim')); from dust12v4 import over_yuv; NAME = 'v4'   # A1's dust goes on over A2
W, H, FPS, TOTAL, HND, X = 1080, 1920, 30, 942, 8, 12
T = [0, 54, 111, 168, 318, 372, 435, 477, 702, 762, 942]          # shot starts in frames
NEW = {1: 'v4', 4: 'v4', 5: 'v3', 6: 'v4', 8: 'v4', 9: 'v3', 10: 'v3'}   # the rest are v2's own clips
CLIPS = [O/f"clips2/A{i}{NEW.get(i, '')}.mp4" for i in range(1, 11)]
START = [t-(HND if i else 0) for i, t in enumerate(T[:-1])]         # film frame of each clip's frame 0
LEN = [T[i+1]-T[i]+(HND if i else 0)+(HND if i < 9 else 0) for i in range(10)]
FS = W*H*3//2

def count(c):
    r = sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',str(c)],capture_output=True,text=True)
    return int(r.stdout.strip() or 0)
for c, n in zip(CLIPS, LEN):
    if count(c) != n: sys.exit(f'{c.name}: {count(c)} frames, want {n}')

class Clip:
    def __init__(s, i):
        s.p = sp.Popen(['ffmpeg','-v','error','-i',str(CLIPS[i]),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-f','rawvideo','-'],stdout=sp.PIPE)
        s.next = START[i]; s.i = i
    def at(s, f):
        while s.next <= f:
            b = s.p.stdout.read(FS); s.next += 1
            if len(b) < FS: sys.exit(f'A{s.i+1} ran out at {f}')
        s.cur = np.frombuffer(b, np.uint8); return s.cur
    def close(s):
        s.p.stdout.read(); s.p.wait()

OUT = {'music': (f'100k-{NAME}-music', 'sound/v4/mix-A.wav'), 'nosong': (f'100k-{NAME}-nosong', 'sound/v4/stem-final.wav')}
TMP = Path(tempfile.mkdtemp(prefix='join4-')); vid = TMP/'video.mp4'          # nothing is deleted here; the system clears it
enc = sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','30','-i','-',
    '-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',str(vid)],stdin=sp.PIPE)
# 5.6 (after clip index 2, A3 > A4): top-to-bottom dissolve, same 12 frames, gradient 40 % of the picture tall. A3's mustard collar
# and A4's eyes share the rows y .25 to .36, so the front crosses just those rows in one step: no visor over his eyes.
G = .4; FRONT = {2: [.06,.13,.20,.28,.38,.62,.76,.89,1.01,1.13,1.24,1.35]}
def rows(F):
    h = (np.arange(H)+.5)/H; q = np.clip((F-h)/G, 0, 1); q = q*q*(3-2*q); r = q.reshape(H//2, 2).mean(1)
    return np.concatenate([np.repeat(q, W), np.repeat(r, W//2), np.repeat(r, W//2)]).astype(np.float32)
live = {}
def get(i, f):
    if i not in live: live[i] = Clip(i)
    b = live[i].at(f)
    return over_yuv(b, f) if i == 1 else b
for f in range(TOTAL):
    i = max(k for k in range(10) if T[k] <= f)
    j = None                                                     # (from, to, weight of to)
    if i < 9 and f >= T[i+1]-X//2: j = (i, i+1, (f-(T[i+1]-X//2)+.5)/X)
    elif i and f < T[i]+X//2: j = (i-1, i, (f-(T[i]-X//2)+.5)/X)
    if j:
        a, b = get(j[0], f).astype(np.float32), get(j[1], f)
        k = rows(FRONT[j[0]][int(j[2]*X)]) if j[0] in FRONT else j[2]
        fr = np.rint(a+(b-a)*k).astype(np.uint8)
    else:
        fr = get(i, f)
        for k in [k for k in live if k < i]: live.pop(k).close()
    enc.stdin.write(fr.tobytes())
enc.stdin.close()
if enc.wait(): sys.exit('encode failed')
for k in live.values(): k.close()

def ff(*a): sp.run(['ffmpeg','-v','error','-y',*map(str, a)],check=True)
for n, (name, wav) in OUT.items():
    ff('-i',vid,'-i',P/wav,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',O/f'{name}.mp4')
# phone copy: two passes to a fixed size, under 9 MB
log = TMP/'pass'
for p in (1, 2):
    a = ['-i',O/f'100k-{NAME}-music.mp4','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','slow','-b:v','2000k','-pix_fmt','yuv420p','-pass',p,'-passlogfile',log]
    ff(*a, *(['-an','-f','null','-'] if p == 1 else ['-c:a','copy','-movflags','+faststart',O/f'100k-{NAME}-phone.mp4']))
ff('-i',O/f'100k-{NAME}-music.mp4','-vf',"fps=4,scale=180:-1,tile=14x9",'-frames:v','1','-q:v','3',O/f'100k-{NAME}-sheet.jpg')
print('done', {x: round((O/x).stat().st_size/1e6, 1) for x in (f'100k-{NAME}-music.mp4',f'100k-{NAME}-nosong.mp4',f'100k-{NAME}-phone.mp4')})
