"""bat_layers.py: the ONE bat (video/s1r5/workB/bat.py, never scaled there) as RGBA cut-outs for scene 5: lying (toe left, as on the almirah) and upright (handle up)."""
import os, sys, cv2, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here+'/../../video/s1r5/workB'); sys.path.insert(0, '.')
import bat
def out(top, deg, name):
    c, m, toe = bat.at(top, deg); ys, xs = np.where(m > .004); s = np.s_[ys.min()-3:ys.max()+4, max(0, xs.min()-3):xs.max()+4]
    cv2.imwrite(f'{here}/layers/{name}.png', np.dstack([c, m*255])[s].clip(0, 255).round().astype(np.uint8)); print(name, c[s].shape[:2], 'handle end', (top[0]-s[1].start, top[1]-s[0].start), 'toe', (toe-[s[1].start, s[0].start]).round(1), 'length', round(bat.LEN, 1))
out((880, 800), -bat.ANG0, 'bat-lying'); out((470, 300), 90-bat.ANG0, 'bat-upright')
