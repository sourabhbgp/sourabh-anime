"""sheet.py: S6-papa-shock.png: six heads on ONE locked skull (steps 0, 2, 3, 5, 6, 7), right column shoulders low, shoulders high, feet. Run with .venv-parler/bin/python"""
import sys,numpy as np,cv2; sys.path.insert(0,'../../work-s2v5'); import comp as C, compose as K
from PIL import Image; from grey import grey
ref=C.load('s1-t2.png'); low=K.body('low-t1',ref,[(0.5,0.5,1,1)]); up=K.body('up-t5',ref,[(0,.55,1,1)])
def on_up(name,k):                                                  # step 7: the same face over the raised collar; the head itself stays the locked one
    f=np.asarray(K.face(low,ref,name,0)).astype(np.float32); g=up.copy(); ku=((up[...,2]-up[...,0]>8)&(np.arange(1254)[:,None]>640)).astype(np.uint8)
    n,l,t,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(ku,cv2.MORPH_CLOSE,np.ones((7,7)))); ku=(l==1+np.argmax(t[1:,4])).astype(np.uint8); n,l,t,_=cv2.connectedComponentsWithStats(1-ku,connectivity=4)
    for i in range(1,n):
        if t[i,4]<4000: ku[l==i]=1
    ku=cv2.dilate(ku,np.ones((7,7))); ku[:771,560:800]=0          # his chin stays in front of the collar
    head=np.zeros(ku.shape,np.float32); head[:640]=1; head=np.maximum(head,K.mask(ku.shape,K.FACE,0)); head=np.maximum(head,(np.arange(1254)[:,None]<690)&(np.arange(1254)[None]<430)); m=head*(1-ku); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)[...,None]
    return grey(Image.fromarray(np.clip(g*(1-m)+f*m,0,255).astype(np.uint8)),k)
S=[('0',K.face(low,ref,'s0-t1',0)),('2',K.face(low,ref,'s2-t3',0)),('3',K.face(low,ref,'s3-t1',.2)),('5',K.face(low,ref,'s5-t1',.5)),('6',K.face(low,ref,'s6-t1',.5)),('7',on_up('s7-t2',.5))]
for n,i in S: i.save(f'g/final-{n}.png')
W,H,G=3344,1882,14; c=Image.new('RGB',(W,H),(250,249,247)); h=(H-3*G)//2; box=(125,0,125+round(850*787/920),850); w=787
for j,(n,i) in enumerate(S): c.paste(i.crop(box).resize((w,h),Image.LANCZOS),(G+(j%3)*(w+G),G+(j//3)*(h+G)))
x=G+3*(w+G); cw=W-x-G; ch=(H-4*G)//3
def fit(im,top):                                                    # fills the panel's width, cut from top (fraction of the height)
    q=im.resize((cw,round(im.height*cw/im.width)),Image.LANCZOS); y=min(round(top*q.height),q.height-ch); return q.crop((0,max(0,y),cw,max(0,y)+ch))
for j,i in enumerate((Image.fromarray(np.clip(low,0,255).astype(np.uint8)),Image.fromarray(np.clip(up,0,255).astype(np.uint8)),Image.open('feet-t2.png').convert('RGB'))): c.paste(fit(i,1 if j<2 else 0),(x,G+j*(ch+G)))
c.save('S6-papa-shock.png')
