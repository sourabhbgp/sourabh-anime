"""round 2 layers -> work/him/layers. python build2.py"""
import sys; B='projects/reel17-website/board/'
for d in ('mo','src'): sys.path.insert(0,B+f'work/{d}')
import numpy as np, json, os
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ThreadPoolExecutor
from key import key,layer
import patches as PT
M=B+'work/mo/'; Q=B+'work/src/'; X=B+'work/fix2/'; L=B+'work/him/layers/'; K=1080/941; S='/private/tmp/claude-501/s/606503624752/scratchpad/'
rd=lambda p:np.asarray(Image.open(p).convert('RGB')).astype(float)
def save(img,p): Image.fromarray(np.clip(img,0,255).astype('uint8')).save(p)
def skin(a,f): return (a>.98)&(f[...,0]>225)&(f[...,1]>125)&(f[...,1]<f[...,0]*.76)&(f[...,2]<f[...,1]*.8)&(f[...,2]>60)
def body(j):
    out,src,(s,dx,dy)=j; a,f=key(src); g=np.array([241,152,86.])/np.median(f[skin(a,f)],0)
    if out[:3] in ('tap','til'):                   # shirt colour of the front pose
        def cl(v,ok): return ok&(v[...,2]>v[...,0]*1.5)&(v[...,2]>45)&(v[...,2]<110)&(v[...,0]<50)
        a0,f0=key(Q+'front-raw.png'); z=np.zeros(a.shape,bool); z[950:1450,560:900]=1; g2=np.median(f0[cl(f0,z)],0)/np.median(f[cl(f,z)],0); c=cl(f,a>.5); m=np.asarray(Image.fromarray((c*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))).astype(float)[...,None]/255; f=np.clip(f*(1+(g2-1)*m),0,255); print(out,'shirt gain',g2.round(3))
    w=np.clip((f[...,0]-f[...,2]-60)/60,0,1)*(f[...,2]>45); f=np.clip(f*(1+(g-1)*w[...,None]),0,255); layer(a,f,s,dx,dy).save(L+out+'.png'); return out
def arm(src,out,k2=None):
    front=rd(Q+'front-raw.png'); d=rd(src)
    if k2:
        r=np.asarray(Image.open(k2).convert('RGB').resize((340,340),3)).astype(float); o=d[880:1220,130:470]; ch=Image.fromarray(((np.abs(r-o).max(2)>45)*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2))
        k=np.asarray(ch).astype(float)[...,None]/255; k[:, 215:]=0; k[150:]=0; d=d.copy(); d[880:1220,130:470]=o*(1-k)+r*k      # fingers only
    H,W=front.shape[:2]; yy=np.arange(H)[:,None]*np.ones((1,W)); xx=np.arange(W)[None]*np.ones((H,1))      # whole drawn shirt and arm, head and neck from the front pose
    k=np.where(xx<560,np.clip((yy-825)/12,0,1),np.clip((yy-868)/14,0,1)); k=np.where((xx>=545)&(xx<575),np.minimum(np.clip((yy-825)/12,0,1),np.clip((yy-868)/14,0,1)+np.clip((575-xx)/30,0,1)),k).clip(0,1)[...,None]
    save(front*(1-k)+d*k,X+out+'-arm.png'); return X+out+'-arm.png'
def tilt(n):
    """similarity b04 -> tilt drawing, then every B mouth and eye patch carried over"""
    t=Image.open(L+n+'.png'); T=np.asarray(t.convert('RGB').resize((540,960),Image.BOX)).astype(float); b=Image.open(M+'b04.png').convert('RGB').resize((1080,1920),3); hb=b.resize((540,960),Image.BOX); c=(757,790)
    def aff(th,dx,dy,z=1.):    # output->input matrix: rotate by th about c, then move
        q=np.deg2rad(th); C,S_=np.cos(q),np.sin(q); ox,oy=(c[0]+dx)*z,(c[1]+dy)*z; return (C,S_,c[0]*z-C*ox-S_*oy,-S_,C,c[1]*z+S_*ox-C*oy)
    y0,y1,x0,x1=325,470,300,460; yy,xx=np.mgrid[y0:y1,x0:x1]; best=(1e9,)
    def scan(ths,dxs,dys):
        nonlocal best
        for th in ths:
            for dx in dxs:
                for dy in dys:
                    a=np.asarray(hb.transform((540,960),Image.AFFINE,aff(th,dx,dy,.5),Image.BILINEAR,)).astype(float)[y0:y1,x0:x1]; e=np.abs(a-T[y0:y1,x0:x1]).mean()
                    if e<best[0]: best=(e,th,dx,dy)
    scan(range(-9,10,3),range(-40,41,10),range(-20,21,10)); _,th,dx,dy=best
    scan((th-1.5,th,th+1.5),range(dx-6,dx+7,3),range(dy-6,dy+7,3)); _,th,dx,dy=best
    scan((th-.7,th,th+.7),range(dx-2,dx+3),range(dy-2,dy+3)); _,th,dx,dy=best; A=aff(th,dx,dy); print(n,best)
    # the drawing's own smile corners go under skin
    t=t.copy(); kk=Image.new('L',(1080,1920),0); dd=ImageDraw.Draw(kk); q_=np.deg2rad(th); C_,S2=np.cos(q_),np.sin(q_)
    for px,py in ((602*K,718*K),(716*K,711*K)): u,v=px-c[0],py-c[1]; X_,Y_=C_*u-S2*v+c[0]+dx,S2*u+C_*v+c[1]+dy; dd.ellipse((X_-17,Y_-16,X_+17,Y_+16),fill=255)
    t.paste((241,152,86,255),(0,0),kk.filter(ImageFilter.GaussianBlur(3))); t.save(L+n+'.png')
    P=json.load(open(M+'pt/pos.json')); full=np.asarray(t).astype(float); out={}
    for q in ('m0','m1','m2','m3','m4','m5','half','shut'):
        p=Image.open(M+f'pt/B-{q}.png'); cv=Image.new('RGBA',(1080,1920)); cv.paste(p,tuple(P[f'B-{q}'])); z=np.asarray(cv).astype(float); z[...,:3]*=z[...,3:]/255
        z=np.dstack([np.asarray(Image.fromarray(z[...,i].astype('float32')).transform((1080,1920),Image.AFFINE,A,Image.BICUBIC)) for i in range(4)]); al=z[...,3:].clip(0,255); rgb=np.where(al>1,z[...,:3]*255/np.maximum(al,1),0).clip(0,255)
        sk=lambda v:(v[...,0]>205)&(v[...,1]>115)&(v[...,1]<v[...,0]*.76)&(v[...,2]<v[...,1]*.82); ok=(al[...,0]>40)&(al[...,0]<230)&sk(rgb)&sk(full); g=np.median(full[ok][:,:3],0)/np.median(rgb[ok],0); w=np.clip(((rgb.max(2)-rgb.min(2))/np.maximum(rgb.max(2),1)-.2)/.3,0,1)[...,None]
        im=Image.fromarray(np.dstack([np.clip(rgb*(1+(g-1)*w),0,255),al]).astype('uint8'),'RGBA'); bb=Image.fromarray(((al[...,0]>1)*255).astype('uint8')).getbbox(); im.crop(bb).save(L+f'{n}-{q}.png'); out[f'{n}-{q}']=list(bb[:2])
    return out
def breathe(n):
    a=np.asarray(Image.open(L+n+'.png')).astype(float); a[...,:3]*=a[...,3:]/255; y=np.arange(1920.)
    for k in range(1,6):
        u=np.clip((y-1000)/560,0,1); src=y+k*(1-u*u*(3-2*u)); i=np.clip(src.astype(int),0,1918); t=(src-i)[:,None,None]; b=a[i]*(1-t)+a[i+1]*t; al=b[...,3:]
        Image.fromarray(np.dstack([np.where(al>0,b[...,:3]*255/np.maximum(al,1),0),al]).clip(0,255).astype('uint8'),'RGBA').save(L+f'{n}-b{k}.png')
if __name__=='__main__':
    P=json.load(open(M+'pt/pos.json')); b=Image.open(M+'b03.png').convert('RGB').resize((1080,1920),3); p=Image.open(M+'pt/F-m0.png'); b.paste(p,tuple(P['F-m0']),p); b.resize((941,1672),3).save(M+'b03n.png')
    import sub; print(sub.paste('t7','b03n',1.0,659.6,636,'bt7n'))
    I=(1,0,0); T5=(1.007,0,3); T6=(1.013,-3,7); T7=(1.02,-6,12); r=lambda n:X+n+'-raw.png'
    J=[('turn-1h',r('a'),I),('turn-3c',r('b'),I),('turn-2n',r('t2n'),I),('turn-3n',r('t3nb'),I),('turn-3bn',r('t3bn'),I),('turn-4n',r('t4n'),I),('turn-5n',r('t5n'),T5),('turn-6n',r('t6n'),T6),('turn-7n',M+'bt7n.png',T7),
       ('bye-h1',r('h1'),I),('bye-h2',r('h2'),T5),('lean-m',r('m1'),(1.03,168,14)),('tilt-1',r('w1b'),I),('turn-3d',r('b2'),I),('tilt-2',r('w2'),I)]
    with ThreadPoolExecutor(4) as ex: print(*ex.map(body,J))
    A=json.load(open(M+'pos-all.json')); A.update({k:v for k,v in P.items() if k[0]=='F'})
    for j in range(8): Image.open(M+f'pt/F-m{j}.png').save(L+f'F-m{j}.png')
    with ThreadPoolExecutor(2) as ex:
        for o in ex.map(tilt,('tilt-1','tilt-2')): A.update(o)
    with ThreadPoolExecutor(3) as ex: list(ex.map(breathe,('front','tilt-1','tilt-2')))
    json.dump(A,open(M+'pos-all.json','w'))
