"""Version C size table: hand-marked character boxes (panel fractions, measured on gridded ekonte panels) pushed through
each shot's framing (crop 1.00 plate + kb zoom/offset) at its first and last frame; draws them on the rendered frames.
Run from the repo root: lab/draw-test/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/size_s1test.py C
Rule (Sourabh): a character at most about half the frame height (pass <= 0.55), no face-filling close-ups (face width
pass <= 0.25 of frame width). Inserts (hands, legs, objects) and over-the-shoulder foreground backs are marked as such."""
import json, os, subprocess, sys
import cv2, numpy as np
V = sys.argv[1] if len(sys.argv) > 1 else 'C'
HERE = os.path.dirname(os.path.abspath(__file__)); PRJ = os.path.dirname(HERE)
OUT = os.path.join(HERE, f'qa-s1test-{V}-size'); os.makedirs(OUT, exist_ok=True)
MP4 = os.path.join(PRJ, 'render', f's1-test-{V}.mp4'); SHOTS = os.path.join(HERE, f's1-test-{V}-shots.json'); T_OFF = 0.0
if V == 's2-s3-C':        # Scenes 2 and 3 C: shot times are joined-mix seconds, the file starts at 34.85
    OUT = os.path.join(HERE, 'qa-s2-s3-C-size'); os.makedirs(OUT, exist_ok=True)
    MP4 = os.path.join(PRJ, 'render', 's2-s3-C.mp4'); SHOTS = os.path.join(HERE, 's2-s3-C-shots.json'); T_OFF = 34.85
W, H = 1080, 1920
# panel -> [(who, body box x0,y0,x1,y1, face box or None, kind)]
BOX = {
    'S1-03a': [('Beta', (0.50, 0.19, 0.83, 0.60), (0.565, 0.22, 0.68, 0.31), 'char'),
               ('Mummy', (0.00, 0.48, 0.40, 0.73), (0.07, 0.49, 0.19, 0.58), 'char')],
    'S1-03b': [('Beta', (0.50, 0.18, 0.84, 0.61), (0.57, 0.21, 0.69, 0.30), 'char'),
               ('Mummy', (0.00, 0.48, 0.40, 0.73), (0.07, 0.49, 0.19, 0.58), 'char')],
    'S1-05b': [('Mummy', (0.00, 0.355, 0.90, 0.78), (0.02, 0.38, 0.28, 0.53), 'char')],
    'S1-06Rb': [('Mummy', (0.03, 0.29, 0.75, 0.73), (0.11, 0.36, 0.30, 0.52), 'char'),
                ('Beta (back, foreground)', (0.65, 0.00, 1.00, 1.00), None, 'ots')],
    'S1-08a': [('Mummy', (0.00, 0.37, 0.55, 0.75), (0.06, 0.40, 0.26, 0.55), 'char')],
    'S1-08b': [('Mummy', (0.00, 0.36, 0.85, 0.72), (0.06, 0.40, 0.26, 0.55), 'char')],
    'S1-09M': [('Beta', (0.37, 0.155, 0.85, 0.61), (0.50, 0.19, 0.63, 0.29), 'char'),
               ('Mummy', (0.00, 0.48, 0.55, 0.72), (0.05, 0.49, 0.18, 0.58), 'char')],
    'S1-11c': [('Beta', (0.66, 0.23, 0.95, 0.61), None, 'char'),
               ('Mummy (back of head, foreground)', (0.00, 0.38, 0.25, 1.00), None, 'ots')],
    'S1-13a': [('Mummy', (0.17, 0.09, 0.72, 0.50), (0.21, 0.10, 0.35, 0.20), 'char')],
    'S1-13b': [('Mummy', (0.17, 0.09, 0.72, 0.50), (0.21, 0.10, 0.35, 0.20), 'char')],
    'S1-07c': [('Mummy', (0.00, 0.29, 0.75, 0.75), (0.15, 0.33, 0.38, 0.47), 'char'),
               ('Beta (back, foreground)', (0.68, 0.00, 1.00, 1.00), None, 'ots')],
    'S1-09r': [('Beta', (0.46, 0.11, 0.94, 0.88), (0.56, 0.15, 0.71, 0.25), 'char'),
               ('Mummy', (0.00, 0.49, 0.45, 0.76), (0.03, 0.50, 0.20, 0.60), 'char')],
    'S1-09g': [('Beta', (0.40, 0.12, 0.62, 0.87), (0.55, 0.15, 0.71, 0.27), 'char'),
               ('Mummy', (0.00, 0.47, 0.36, 0.66), (0.03, 0.48, 0.15, 0.57), 'char')],
    'S1-09q': [('Beta', (0.40, 0.12, 0.62, 0.87), (0.55, 0.15, 0.71, 0.27), 'char'),
               ('Mummy', (0.00, 0.47, 0.36, 0.66), (0.03, 0.48, 0.15, 0.57), 'char')],
    'S1-09W1': [('Beta', (0.37, 0.155, 0.85, 0.61), (0.47, 0.19, 0.63, 0.29), 'char'),
               ('Mummy', (0.00, 0.48, 0.55, 0.72), (0.05, 0.49, 0.18, 0.58), 'char')],
    'S1-09h1': [('Beta', (0.42, 0.16, 0.82, 0.87), (0.52, 0.20, 0.70, 0.30), 'char'),
               ('Mummy', (0.00, 0.48, 0.55, 0.76), (0.04, 0.49, 0.19, 0.60), 'char')],
    'S1-09c': [('Beta', (0.44, 0.16, 0.82, 0.87), (0.55, 0.20, 0.72, 0.30), 'char'),
               ('Mummy', (0.00, 0.48, 0.55, 0.76), (0.04, 0.49, 0.19, 0.60), 'char')],
    'S1-09d': [('Beta', (0.42, 0.16, 0.82, 0.87), (0.46, 0.20, 0.66, 0.30), 'char'),
               ('Mummy', (0.00, 0.48, 0.55, 0.76), (0.04, 0.49, 0.19, 0.60), 'char')],
    # Scenes 2 and 3 (measured the same way on the gridded ekonte panels)
    'S2-02a': [('Mummy', (0.00, 0.19, 0.55, 0.68), (0.25, 0.23, 0.37, 0.35), 'char')],
    'S2-04a': [('Mummy', (0.00, 0.19, 0.55, 0.68), (0.25, 0.23, 0.37, 0.35), 'char')],
    'S2-04b': [('Mummy', (0.00, 0.19, 0.55, 0.70), (0.25, 0.24, 0.37, 0.36), 'char')],
    'S2-05b': [('Mummy', (0.00, 0.46, 0.60, 0.75), (0.02, 0.47, 0.18, 0.58), 'char')],
    'S3-01b': [('Mummy', (0.00, 0.37, 0.42, 0.80), (0.00, 0.42, 0.20, 0.60), 'char')],
    'S3-03a': [('Beta', (0.61, 0.22, 0.83, 0.62), (0.64, 0.23, 0.74, 0.31), 'char'),
               ('Mummy', (0.00, 0.45, 0.65, 0.72), (0.02, 0.46, 0.14, 0.56), 'char')],
    'S3-03b': [('Beta', (0.52, 0.24, 0.80, 0.62), (0.62, 0.26, 0.72, 0.33), 'char'),
               ('Mummy', (0.00, 0.45, 0.65, 0.72), (0.02, 0.46, 0.14, 0.56), 'char')],
    'S3-07a': [('Mummy', (0.00, 0.45, 0.66, 0.72), (0.02, 0.46, 0.14, 0.56), 'char')],
    'S3-08a': [('Beta', (0.62, 0.22, 0.85, 0.62), (0.66, 0.23, 0.76, 0.30), 'char'),
               ('Mummy', (0.00, 0.45, 0.66, 0.72), (0.02, 0.46, 0.14, 0.56), 'char')],
    'S3-08b': [('Beta', (0.51, 0.24, 0.70, 0.62), (0.57, 0.25, 0.66, 0.32), 'char'),
               ('Mummy', (0.00, 0.45, 0.66, 0.72), (0.02, 0.46, 0.14, 0.56), 'char')],
    'S3-10a': [('Mummy', (0.00, 0.38, 0.85, 0.82), (0.00, 0.40, 0.25, 0.58), 'char')],
    'S3-10b': [('Mummy', (0.00, 0.38, 0.85, 0.82), (0.00, 0.40, 0.25, 0.58), 'char')],
    'S3-11c': [('Mummy (back of head, foreground)', (0.00, 0.38, 0.25, 1.00), None, 'ots')],
}
INSERT = {'S1-09P': 'insert: his point of view, the floor', 'S1-07g1': 'insert: her hand, the box (the drawn fall)', 'S1-04a': 'insert: her hand, his legs', 'S1-12p1': 'insert: her hand', 'S1-07f1': 'insert: her hand, the box (the drawn fall)', 'S2-01b': 'insert: her hand, the floor', 'S2-03b': 'insert: her fingertips, a tablet', 'S3-02a': 'insert: the spill',
          'S3-04a': 'insert: his phone over his shoulder', 'S3-05b': 'insert: his hand, the plug', 'S3-09a': 'insert: the socket',
          'S1-04b': 'insert: her hand, his legs', 'S1-07a': 'insert: her hand, his legs', 'S1-07Fa': 'insert: floor, his shoes',
          'S1-10c': 'insert: hands', 'S1-10e': 'insert: her hand', 'S1-12b': 'insert: her hand'}

def to_screen(box, z, xy):
    x0, y0, x1, y1 = box
    f = lambda u, v: (W / 2 + xy[0] + z * (u * W - W / 2), H / 2 + xy[1] + z * (v * H - H / 2))
    a, b = f(x0, y0); c, d = f(x1, y1)
    return a, b, c, d

def clip(b):
    a, bb, c, d = b
    return max(a, 0), max(bb, 0), min(c, W), min(d, H)

shots = json.load(open(SHOTS))
for s in shots:
    s['a'] -= T_OFF; s['b'] -= T_OFF
rows = []; sheet = []
for s in shots:
    p = s['imgs'][0]['panel']
    for tag, t in (('first', s['a'] + 1 / 30), ('last', s['b'] - (3 if s is shots[-1] else 1) / 30)):
        if 'cam' in s:
            z = s['cam'].get('z0', s['cam']['z']) if tag == 'first' else s['cam']['z']
            xy = s['cam']['xy0'] if tag == 'first' else s['cam']['xy1']
        else:
            z = s['z0'] if tag == 'first' else s['z1']; xy = (0, 0)
        png = os.path.join(OUT, f'{s["name"]}-{tag}.png')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{t:.3f}', '-i', MP4, '-frames:v', '1', png], check=True)
        im = cv2.imread(png)
        ents = []
        if p in BOX and s['crop'] == 1.0:
            for who, body, face, kind in BOX[p]:
                bs = clip(to_screen(body, z, xy)); hgt = max(0, bs[3] - bs[1]) / H
                fw = None
                if face:
                    fs = clip(to_screen(face, z, xy)); fw = max(0, fs[2] - fs[0]) / W
                    cv2.rectangle(im, (int(fs[0]), int(fs[1])), (int(fs[2]), int(fs[3])), (0, 255, 255), 3)
                cv2.rectangle(im, (int(bs[0]), int(bs[1])), (int(bs[2]), int(bs[3])), (0, 0, 255) if kind == 'char' else (255, 0, 0), 4)
                ok = kind != 'char' or (hgt <= 0.55 and (fw is None or fw <= 0.25))
                ents.append(dict(who=who, height=round(hgt, 2), face_w=None if fw is None else round(fw, 2), kind=kind,
                                 verdict='pass' if ok else 'FAIL'))
        else:
            ents.append(dict(who=INSERT.get(p, 'insert'), kind='insert', verdict='n/a (insert)'))
        rows.append(dict(shot=s['name'], panel=p, frame=tag, zoom=z, ents=ents))
        cv2.putText(im, f'{s["name"]} {tag}', (20, 70), 0, 2, (0, 0, 255), 5)
        sheet.append(cv2.resize(im, (216, 384)))
while len(sheet) % 10: sheet.append(np.zeros_like(sheet[0]))
cv2.imwrite(os.path.join(OUT, 'size-sheet.jpg'), np.vstack([np.hstack(sheet[i:i + 10]) for i in range(0, len(sheet), 10)]))
json.dump(rows, open(os.path.join(OUT, 'size.json'), 'w'), indent=1)
for r in rows:
    print(r['shot'], r['panel'], r['frame'], r['zoom'], '; '.join(
        f"{e['who']}: h {e.get('height')} face {e.get('face_w')} {e['verdict']}" if e['kind'] != 'insert' else e['who'] for e in r['ents']))
