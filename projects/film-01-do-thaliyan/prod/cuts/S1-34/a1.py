"""a1: plate, base drawing registered + matted. Working files /tmp/s1lib/s34/."""
import sys, os, numpy as np
sys.path.insert(0, 'prod/lib'); import s1lib as L
T = '/tmp/s1lib/s34/'; C = 'prod/cuts/S1-34/'
if not os.path.exists(T + 'plate.png'): L.up2('prod/masters/ARRIVE.png', T + 'plate.png')
if not os.path.exists(T + 'base-up.png'): L.up2(C + 'base2-raw.png', T + 'base-up.png')
plate = L.load(T + 'plate.png')
INBOX = [640, 360, 2000, 1882]
full, m, info = L.pose(T + 'base-up.png', base=plate, plate=plate, exclude=[INBOX], inbox=INBOX)
np.save(T + 'base-m.npy', m); L.save(info['fg'], T + 'base-fg.png'); L.save(full, T + 'base-full.png')
# look: matte over magenta, half size
mg = np.zeros_like(full); mg[..., 0] = 255; mg[..., 2] = 255
v = L.paste(mg, info['fg'], m)[360:1882, 640:2000]
from PIL import Image
Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).resize((680, 761), Image.LANCZOS).save(C + 'chk/base-matte.jpg', quality=90)
ys, xs = np.where(m > 0.5); print('figure bbox plate px', xs.min(), ys.min(), xs.max(), ys.max())
