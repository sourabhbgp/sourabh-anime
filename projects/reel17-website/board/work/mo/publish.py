import sys,json; B='projects/reel17-website/board/'; sys.path.insert(0,B+'work/src')
from key import publish; from PIL import Image
L=B+'work/him/layers/'; pos=json.load(open(B+'work/mo/pos-all.json')); plate=Image.open(B+'work/plate-room.png').convert('RGBA')
for i,parts,note in (('S1-03',['front','face-A'],'new face: oh, it is you; brows up, smile starting'),('S1-05',['arm-thumb','face-C','C-m0'],'new face: quietly proud, a little shy'),('S1-05b',['arm-thumb','face-C','C-m0','C-page'],'same, eyes on the page'),('S1-07',['bye','E-m0'],'new smile: easy and natural')):
    c=Image.open(L+parts[0]+'.png').copy()
    for n in parts[1:]: c.alpha_composite(Image.open(L+n+'.png'),tuple(pos[n]))
    c.save(B+f'work/{i}-him.png'); p=plate.copy(); p.alpha_composite(c); publish(i,p.convert('RGB'),note)
