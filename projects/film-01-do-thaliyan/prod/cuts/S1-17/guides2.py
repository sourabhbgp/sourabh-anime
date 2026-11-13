"""S1-17 pose guides, simple form (as lab/gif-test C-refs): each GIF frame upscaled and pasted whole at its place in OUR framing."""
import numpy as np, cv2, json
from PIL import Image
D='prod/cuts/S1-17/'
g=Image.open(D+'gif/guide2.gif'); W=Image.open('prod/cuts/g2/plates/gen-W.png').convert('RGB')
S,OX,OY=4.10,372,5
for i in range(g.n_frames):
    g.seek(i); f=g.convert('RGB').resize((int(round(217*S)),int(round(216*S))),Image.BICUBIC)
    o=W.copy(); o.paste(f,(OX,OY)); o.save(D+'gif/R%02d.png'%(i+1))
