import sys, numpy as np
from PIL import Image
sys.path.insert(0, '..'); sys.path.insert(0, '.')
import shots as S, layers as L
F = '../../../board/frames/'
for name in ['S1-01', 'S1-03c', 'S1-03d', 'S1-07t']:
    p = np.asarray(Image.open(F + name + '.png').convert('RGB'))
    c = S.build(name, p)
    o = p.astype(np.float32) * 0.6
    for k, col in (('far', (0, 0, 255)), ('mid', (255, 0, 255))):
        if k in c['mattes']:
            m = c['mattes'][k][..., None]; o = o * (1 - 0.35 * m) + 0.35 * m * np.array(col)
    if c['keep'] is not None:
        m = c['keep'][..., None]; o = o * (1 - 0.5 * m) + 0.5 * m * np.array((255, 255, 0))
    if c['ground'] is not None:
        m = c['ground'].mask[..., None]; o = o * (1 - 0.3 * m) + 0.3 * m * np.array((0, 255, 0))
    for f in c['flutters']:
        m = (f.alpha * f.weight)[..., None]; o = o * (1 - 0.8 * m) + 0.8 * m * np.array((255, 60, 0))
    Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save('work/mask_' + name + '.png')
    print(name, 'ground pts', len(c['ground'].pts) if c['ground'] else 0)
