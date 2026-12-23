"""bodies: one torso and head for every facing pose, only the right arm zone changes; keyed to work/him/layers"""
import sys; sys.path.insert(0,'projects/reel17-website/board/work/mo'); sys.path.insert(0,'projects/reel17-website/board/work/src')
import numpy as np, json, os, shutil
from PIL import Image,ImageDraw,ImageFilter
from key import key,layer
from concurrent.futures import ThreadPoolExecutor
B='projects/reel17-website/board/'; M=B+'work/mo/'; Q=B+'work/src/'; L=B+'work/him/layers/'; K=1080/941
rd=lambda p:np.asarray(Image.open(p).convert('RGB')).astype(float)
front=rd(Q+'front-raw.png'); H,W=front.shape[:2]
def arm(p):
    """drawing's arm side over the front base; the seam follows where both drawings agree"""
    d=rd(p); dif=np.abs(d-front).max(2); m=np.zeros((H,W)); m[880:, :560]=1; m[1400:, :650]=1
    # changed area only, grown, inside the arm zone
    ch=Image.fromarray(((dif>40)*(m>0)*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(4))
    k=np.asarray(ch).astype(float)/255; edge=np.where(np.arange(H)[:,None]<1400,np.clip((560-np.arange(W))/30,0,1)[None],np.clip((650-np.arange(W))/12,0,1)[None]); k=(k*edge*(m>0))[...,None]
    return front*(1-k)+d*k,dif
def facepatch(n,base,c,r):
    """whole feature area of a mood as an overlay"""
    e=rd(base+'.png'); g0,g1,h0,h1=560,780,550,770
    k=Image.new('L',(W,H),0); ImageDraw.Draw(k).ellipse((c[0]-r[0],c[1]-r[1],c[0]+r[0],c[1]+r[1]),fill=255); k=np.asarray(k.filter(ImageFilter.GaussianBlur(5))).astype(float)
    k*= (e[...,1]-np.maximum(e[...,0],e[...,2])<18); e[...,1]=np.minimum(e[...,1],np.maximum(e[...,0],e[...,2]))   # no green from the hair edges
    im=Image.fromarray(np.dstack([e,k]).astype('uint8'),'RGBA'); ch=[x.resize((1080,1920),Image.BICUBIC) for x in im.split()]; im=Image.merge('RGBA',ch); bb=ch[3].point(lambda v:255*(v>1)).getbbox(); im.crop(bb).save(L+f'face-{n}.png'); return n,bb[:2]
def body(j):
    out,src,isarm=j
    if isarm: d,_=arm(src); t=M+f'.{out}.png'; Image.fromarray(d.clip(0,255).astype('uint8')).save(t); a,f=key(t); os.remove(t)
    else: a,f=key(src)
    # same skin as the front pose in every drawing (cloth and hair keep their colour)
    z=(a>.98)&(f[...,0]>225)&(f[...,1]>125)&(f[...,1]<f[...,0]*.76)&(f[...,2]<f[...,1]*.8)&(f[...,2]>60); med=np.median(f[z],0); g=np.array([241,152,86.])/med
    warm=np.clip((f[...,0]-f[...,2]-60)/60,0,1)*(f[...,2]>45); f=np.clip(f*(1+(g-1)*warm[...,None]),0,255); print(out,med.round())
    s,dx,dy={'turn-7':(1.02,-6,12),'turn-6':(1.013,-3,7),'turn-5':(1.007,0,3)}.get(out,(1,0,0))
    layer(a,f,s,dx,dy).save(L+out+'.png'); return out
J=[('front',Q+'front-raw.png',0),('arm-palm',Q+'S1-04-raw.png',1),('arm-thumb',Q+'S1-05-raw.png',1)]+[('arm-'+n,M+n+'-raw.png',1) for n in ('a1','a2','b1','b2','c1','c2')]
J+=[('lean',Q+'S1-06-fin.png',0),('bye',M+'b07.png',0)]+[('lean-'+n[1:],M+f'b{n}.png',0) for n in ('l1','l2','l3')]+[('turn-'+n[1:],M+(f'{n}s-raw.png' if os.path.exists(M+f'{n}s-raw.png') else f'{n}-raw.png'),0) for n in ('t2','t3','t3b','t4','t5','t6')]+[('turn-7',M+'bt7.png',0)]
if __name__=='__main__':
    only=sys.argv[1:]
    with ThreadPoolExecutor(4) as ex: print(*ex.map(body,[j for j in J if not only or any(j[0].startswith(o) for o in only)]))
    for n in ('S1-02','S1-02b'): shutil.copy(B+f'work/{n}-him.png',L+f'back{"-press" if n[-1]=="b" else ""}.png')
    P=json.load(open(M+'pt/pos.json'))
    for n,b in (('A',M+'b03'),('B',M+'b04'),('C',M+'b05')): k,p=facepatch(n,b,(659,660),(142,132)); P['face-'+n]=[int(v) for v in p]
    for f in os.listdir(M+'pt'):
        if f.endswith('.png'): shutil.copy(M+'pt/'+f,L+f)
    json.dump(P,open(M+'pos-all.json','w'))
    sh=Image.new('RGB',(9*220,392),(90,90,120))
    for i,n in enumerate(('front','arm-a1','arm-a2','arm-palm','arm-b1','arm-b2','arm-thumb','arm-c1','arm-c2')):
        q=Image.new('RGBA',(1080,1920),(235,235,235,255)); q.alpha_composite(Image.open(L+n+'.png')); p=Image.open(L+'face-C.png'); q.alpha_composite(p,tuple(P['face-C'])); sh.paste(q.convert('RGB').resize((220,391),3),(i*220,0))
    sh.save('/private/tmp/claude-501/s/606503624752/scratchpad/bod.jpg',quality=92)
