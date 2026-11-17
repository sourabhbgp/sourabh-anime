import sys; sys.argv=['x']
from pathlib import Path
import importlib.util, numpy as np
from PIL import Image, ImageDraw
__file__=str(Path('walk/wface.py').resolve()); exec(open('walk/wface.py').read().split('# placement:')[0])
tiles=[]
for nm,(m,hb),F,(cx,ty) in [('A',PH_['A'],A,(534,630)),('B',PH_['B'],B,(220,600))]+[(str(j),meas[j],D[j],(CX[j],TY[j]+30)) for j in (5,8,9,11,14,15,17,19)]:
    x0,y0=cx-90,ty-70
    c=F[y0:y0+180,x0:x0+180].copy(); mm=m[y0:y0+180,x0:x0+180]; c[~mm]*=0.35
    t=Image.fromarray(c.astype(np.uint8)).resize((270,270)); d=ImageDraw.Draw(t)
    if hb: d.rectangle([(hb[0]-x0)*1.5,(hb[1]-y0)*1.5,(hb[2]-x0)*1.5,(hb[3]-y0)*1.5],outline=(255,0,0))
    d.text((4,4),nm,fill=(255,0,0)); tiles.append(t)
sh=Image.new('RGB',(270*5,540))
for k,t in enumerate(tiles): sh.paste(t,((k%5)*270,(k//5)*270))
sh.save('walk/work/dbg.png')
