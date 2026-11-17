import sys
from PIL import Image
D='/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/JOIN/work/qa15/S3b/'
# crop.py out.png gamma frame:x0,y0,x1,y1 ... (side by side, 1:1)
out=sys.argv[1]; g=float(sys.argv[2]); ims=[]
for a in sys.argv[3:]:
    n,b=a.split(':'); box=tuple(int(v) for v in b.split(','))
    im=Image.open(D+'f/%04d.jpg'%int(n)).convert('RGB').crop(box)
    if g!=1:
        lut=[min(255,int(255*((v/255)**(1/g)))) for v in range(256)]*3; im=im.point(lut)
    ims.append(im)
W=sum(i.width for i in ims)+6*(len(ims)-1); H=max(i.height for i in ims)
S=Image.new('RGB',(W,H),(255,0,255)); x=0
for i in ims: S.paste(i,(x,0)); x+=i.width+6
S.save(D+'hands/'+out); print(out,S.size)
