"""round 3 layers -> work/him/layers. python build3.py (after fix2/build2.py)"""
import sys; B='projects/reel17-website/board/work/'; sys.path[:0]=[B+'src',B+'fix2',B+'mo']
import numpy as np; from PIL import Image,ImageDraw,ImageFilter
from key import key,layer,measure
from build2 import skin,rd,save
Q=B+'src/'; X=B+'fix3/'; Y=B+'fix2/'; M=B+'mo/'; L=B+'him/layers/'; K=1080/941
def soft(m,r): return np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)[...,None]/255
def poly(pts,r,size=(941,1672)): m=Image.new('L',size,0); ImageDraw.Draw(m).polygon(pts,fill=255); return np.asarray(m.filter(ImageFilter.GaussianBlur(r))).astype(float)[...,None]/255
shirt=lambda v,a:(a>.5)&(v[...,2]>v[...,0]*1.5)&(v[...,2]>45)&(v[...,2]<115)&(v[...,0]<50)
def match(a,f,ref,box):
    """skin to the film's skin, shirt to the neighbour drawing's shirt"""
    a0,f0=ref; z=np.zeros(a.shape,bool); x0,y0,x1,y1=box; z[y0:y1,x0:x1]=1
    g=np.median(f0[shirt(f0,a0)&z],0)/np.median(f[shirt(f,a)&z],0); f=np.clip(f*(1+(g-1)*soft(shirt(f,a),1.5)),0,255)
    h=np.array([241,152,86.])/np.median(f[skin(a,f)],0); w=np.clip((f[...,0]-f[...,2]-60)/60,0,1)*(f[...,2]>45); print('shirt',g.round(2),'skin',h.round(2)); return a,np.clip(f*(1+(h-1)*w[...,None]),0,255)
def mix(p,q,k): return p[0]*(1-k[...,0])+q[0]*k[...,0], p[1]*(1-k)+q[1]*k
def head(raw,out,ref):
    """drawn body, approved front head on top (so every mouth and eye patch fits)"""
    f=match(*key(Q+'front-raw.png'),key(Q+'front-raw.png'),(560,950,900,1450)); d=match(*key(raw),f,ref); H,W=f[0].shape; yy=np.arange(H)[:,None]*np.ones((1,W)); print(out,measure(*d),measure(*f))
    k=np.maximum(np.clip((726-yy)/8,0,1)[...,None],poly([(588,712),(732,712),(718,733),(686,762),(660,770),(634,762),(602,733)],2)); im=np.asarray(layer(*mix(d,f,k))).copy()
    m=im[:900,:,3]>60; fl=Image.fromarray((m*255).astype('uint8')).copy(); ImageDraw.floodfill(fl,(757,700),128); isl=(np.asarray(fl)==255); print(out,'loose specks removed, px',int(isl.sum())); assert isl.sum()<1500; near=np.asarray(Image.fromarray((isl*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0; im[:900][near&~(np.asarray(fl)==128)]=0      # bits of hair light not joined to him
    Image.fromarray(im,'RGBA').save(L+out+'.png')
if __name__=='__main__':
    head(X+'talk-raw.png','look',(600,1000,850,1400)); head(X+'n2b-raw.png','rise',(600,1000,850,1400))
    b2=match(*key(Y+'b2-raw.png'),key(Q+'front-raw.png'),(600,950,850,1400)); k5=match(*key(X+'k5-raw.png'),b2,(600,950,800,1400)); k6=match(*key(X+'k6-raw.png'),b2,(600,950,800,1400))
    z=poly([(-40,760),(-40,1720),(652,1720),(652,860),(560,760)],4); kd=mix(b2,k5,z); layer(*kd).save(L+'key-down.png')
    h=poly([(240,820),(425,820),(425,1000),(240,1000)],4); layer(*mix(kd,k6,h)).save(L+'key-up.png')
    layer(*match(*key(X+'n1-raw.png'),key(Q+'front-raw.png'),(600,1000,850,1400))).save(L+'look-1.png')
    t7=rd(X+'t7c-raw.png'); n=rd(M+'bt7n.png'); s=lambda v:np.median(v[765:785,620:700].reshape(-1,3),0); e=Image.new('L',(941,1672),0); ImageDraw.Draw(e).polygon([(604,694),(722,694),(716,730),(690,754),(636,754),(612,730)],fill=255); e=np.asarray(e.filter(ImageFilter.GaussianBlur(5))).astype(float)[...,None]/255
    save(t7*(1-e)+n*s(t7)/s(n)*e,X+'t7cn.png'); T7=(1.02,-6,12)
    for r,o in ((X+'t7c-raw.png','turn-7'),(X+'t7cn.png','turn-7n')): layer(*match(*key(r),key(Q+'front-raw.png'),(600,1000,850,1400)),*T7).save(L+o+'.png')
    a=np.asarray(Image.open(L+'lean-m.png')).astype(float); bx=(slice(1340,1480),slice(370,580)); c=a[bx]; r,g,b=c[...,0],c[...,1],c[...,2]
    gr=soft((g>r*.86)&(g>b*1.25)&(g>45)&(c[...,3]>30),1); lum=np.clip(c[...,:3].max(2,keepdims=True)/150,0,1.1); c[...,:3]=c[...,:3]*(1-gr)+np.array([176,116,6.])*lum*gr; a[bx]=c
    q=(slice(1395,1450),slice(425,535)); c=a[q]; m9=np.dstack([np.asarray(Image.fromarray(c[...,i].astype('uint8')).filter(ImageFilter.MedianFilter(13))) for i in range(3)]).astype(float); ok=soft((m9[...,0]>165)&(c[...,0]>110)&(c[...,2]>30)&(m9[...,1]<m9[...,0]*.72),1); c[...,:3]=c[...,:3]*(1-ok)+m9*ok; a[q]=c      # specks on the arm
    Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').save(L+'lean-m.png')
