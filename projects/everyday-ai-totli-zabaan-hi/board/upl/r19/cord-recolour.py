import json,sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
B='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/board/'
SRC=B+'frames-r19src/'; DST=B+'ekonte/'
CFG=json.load(open(sys.argv[1])); write='--write' in sys.argv
prev=[]
for name,c in CFG.items():
    im=Image.open(SRC+name+'.png').convert('RGB'); a=np.array(im).astype(float)
    m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for box in c.get('box',[]): d.rectangle(box,fill=255)
    for pl in c.get('band',[]):
        pts=[tuple(p) for p in pl['p']]; d.line(pts,fill=255,width=pl['w'],joint='curve')
        r=pl['w']//2
        for p in pts: d.ellipse([p[0]-r,p[1]-r,p[0]+r,p[1]+r],fill=255)
    for box in c.get('ex',[]): d.rectangle(box,fill=0)
    reg=np.array(m.filter(ImageFilter.GaussianBlur(1.5))).astype(float)/255
    L=a.mean(2); ch=a.max(2)-a.min(2)
    c0=c.get('c0',75); l0=c.get('l0',105)
    w=np.clip((c0-ch)/30,0,1)*np.clip((L-l0)/40,0,1)*(np.clip((a[...,0]-a[...,2]+5)/10,0,1) if c.get('blue',True) else 1)*reg
    w=np.array(Image.fromarray((w*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)/255
    k=c.get('k',0.60)
    g=L[...,None]*k*np.array([1.04,1.0,0.96])  # warm-lit mid grey
    out=a*(1-w[...,None])+g*w[...,None]
    O=Image.fromarray(np.clip(out,0,255).astype(np.uint8))
    if write: O.save(DST+name+'.png')
    bb=c['view']; z=c.get('z',3)
    A=im.crop(bb); A=A.resize((int(A.width*z),int(A.height*z)),Image.LANCZOS)
    C=O.crop(bb); C=C.resize(A.size,Image.LANCZOS)
    M=Image.fromarray((w*255).astype(np.uint8)).crop(bb).resize(A.size).convert('RGB')
    T=Image.new('RGB',(A.width*3+8,A.height+14),'white'); T.paste(A,(0,14)); T.paste(C,(A.width+4,14)); T.paste(M,(2*A.width+8,14))
    ImageDraw.Draw(T).text((2,1),name,fill='black'); prev.append(T)
W=sum(t.width for t in prev)+6*len(prev); H=max(t.height for t in prev)
S=Image.new('RGB',(W,H),'white'); x=0
for t in prev: S.paste(t,(x,0)); x+=t.width+6
S.save(sys.argv[2])
