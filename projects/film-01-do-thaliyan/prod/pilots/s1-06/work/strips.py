from PIL import Image
import numpy as np
C='prod/pilots/s1-06/check/'
def strip(fr,box,scale,name,cols):
    w=int((box[2]-box[0])*scale); h=int((box[3]-box[1])*scale); rows=(len(fr)+cols-1)//cols
    s=Image.new('RGB',(cols*w,rows*h))
    for i,f in enumerate(fr): s.paste(Image.open(C+'f/%03d.png'%(f+1)).crop(box).resize((w,h),Image.LANCZOS),((i%cols)*w,(i//cols)*h))
    s.save(C+name,quality=90)
strip([0,5,6,10,11,13,15,17,18,20,21,24],(960,160,1640,940),0.56,'action.jpg',6)
strip([24,25,26,64,65,66,67,68,69,107],(1090,180,1450,460),1.05,'eyes.jpg',5)
strip([0,53,107],(250,0,1000,760),0.85,'post-wall.jpg',3)
prev=None; out=[]
for i in range(1,109):
    a=np.asarray(Image.open(C+'f/%03d.png'%i).convert('L').resize((480,270)),np.float32)
    if prev is not None: out.append(np.abs(a-prev).mean())
    prev=a
print('frame step diff x100:',' '.join('%d'%(v*100) for v in out))
