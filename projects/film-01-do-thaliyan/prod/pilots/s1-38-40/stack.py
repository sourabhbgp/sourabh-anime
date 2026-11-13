"""stack.py: the face as it stacks in the film. STACKS = name -> [patches bottom to top]. Writes chk/stack-<name>.png (face crop, 2x)."""
import json
from PIL import Image
man = json.load(open('patches/manifest.json')); X, Y, N = man['crop']
base = Image.open('chk/state-base.png').convert('RGBA')
STACKS = {'1-smile': [], '2-stiff_ib': ['stiff_ib-UPPER', 'stiff_ib-LOWER'], '3-stiff': ['stiff-UPPER', 'stiff-LOWER'],
          '4-sink_ib': ['stiff-UPPER', 'sink_ib-LOWER'], '5-level': ['stiff-UPPER', 'level-LOWER'],
          '6-drop_ib': ['drop_ib-UPPER', 'drop_ib-LOWER'], '7-dropped': ['dropped-UPPER', 'dropped-LOWER'],
          '8-low_ib': ['low_ib-UPPER', 'dropped-LOWER'], '9-low': ['low-UPPER', 'dropped-LOWER'],
          '10-pressed': ['low-UPPER', 'pressed-LOWER']}
if __name__ == '__main__':
    for k, ps in STACKS.items():
        im = base.copy()
        for p in ps:
            m = man['patches'][p]; im.alpha_composite(Image.open('patches/%s.png' % p), (m['x']-X, m['y']-Y))
        im.convert('RGB').crop((120, 230, 1080, 1230)).save('chk/stack-%s.png' % k)
