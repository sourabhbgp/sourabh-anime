"""Per panel: 2x2 grids of the returned cells -> align_mouths.py cut -> named mouths + check.png."""
import json, os, shutil, subprocess, sys
from PIL import Image
from faces import PROJ
PY = os.path.join(PROJ, '../../.venv-parler/bin/python'); AM = os.path.join(PROJ, '../../scripts/align_mouths.py')
CELLS = os.path.join(PROJ, 'board/chatgpt/mouths-s1/cells')
MOUTH = {p: (0.5, 0.6) for p in ['S1-05a','S1-05b','S1-05c','S1-06Ra','S1-06Rb','S1-08a','S1-08b','S1-13a','S1-13b','S3-10a','S3-10b','S1-03a','S1-03b','S1-06a','S1-06b','S1-09b','S1-09M','S1-11b']}
def grid2(files, dst):
    ims = [Image.open(f).convert('RGB') for f in files]; S = ims[0].size[0]; g = 48
    sh = Image.new('RGB', (2 * S + 3 * g, 2 * S + 3 * g), 'white')
    for i, im in enumerate(ims):
        sh.paste(im.resize((S, S)), (g + (i % 2) * (S + g), g + (i // 2) * (S + g)))
    sh.save(dst)
def run(panel, names, mx=None, my=None):
    d = os.path.join(PROJ, 'video-lip/mouths', panel)
    S = Image.open(os.path.join(d, 'face.png')).size[0]
    fx, fy = MOUTH[panel]; mx = mx if mx is not None else fx * S; my = my if my is not None else fy * S
    groups = [names[i:i + 4] for i in range(0, len(names), 4)]
    allfits = []
    for gi, grp in enumerate(groups):
        files = [os.path.join(CELLS, f'{panel}-{n}.png') if n != 'rest' else os.path.join(d, 'face.png') for n in grp]
        while len(files) < 4: files.append(files[-1])
        w = d if gi == 0 else os.path.join(d, f'_g{gi}')
        if gi: os.makedirs(w, exist_ok=True); shutil.copy(os.path.join(d, 'face.png'), w); shutil.copy(os.path.join(d, 'box.json'), w)
        grid2(files, os.path.join(w, f'grid{gi}.png'))
        r = subprocess.run([PY, AM, 'cut', w, os.path.join(w, f'grid{gi}.png'), str(mx), str(my)], capture_output=True, text=True)
        print(panel, grp, r.stdout.strip().replace('\n', ' | '), r.stderr[-300:])
        for i, n in enumerate(grp):
            shutil.move(os.path.join(w, f'mouth{i}.png'), os.path.join(d, f'{n}.png'))
        for i in range(len(grp), 4):
            p = os.path.join(w, f'mouth{i}.png'); os.path.exists(p) and os.remove(p)
        if gi: allfits += json.load(open(os.path.join(w, 'box.json')))['fits']; shutil.rmtree(w)
        else: os.rename(os.path.join(d, 'check.png'), os.path.join(d, 'check-0.png'))
    # one check strip: original + every mouth
    face = Image.open(os.path.join(d, 'face.png')).convert('RGBA')
    strip = Image.new('RGB', (S * (len(names) + 1), S), 'white'); strip.paste(face.convert('RGB'), (0, 0))
    for i, n in enumerate(names):
        c = face.copy(); c.alpha_composite(Image.open(os.path.join(d, f'{n}.png'))); strip.paste(c.convert('RGB'), (S * (i + 1), 0))
    strip.save(os.path.join(d, 'check.png')); os.remove(os.path.join(d, 'check-0.png'))
    meta = json.load(open(os.path.join(d, 'box.json'))); meta['names'] = names
    meta['fits_extra'] = allfits; json.dump(meta, open(os.path.join(d, 'box.json'), 'w'), indent=1)
if __name__ == '__main__':
    panel = sys.argv[1]; names = sys.argv[2].split(',')
    mx = float(sys.argv[3]) if len(sys.argv) > 3 else None; my = float(sys.argv[4]) if len(sys.argv) > 4 else None
    run(panel, names, mx, my)
