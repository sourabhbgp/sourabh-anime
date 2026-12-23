"""mouth and eye overlays from the sheets, registered on each mood's own face -> pt/<mood>-m0..5.png, -half, -shut|-page (RGBA on 1080x1920, cropped; pos.json)"""
import sys; sys.path.insert(0,'projects/reel17-website/board/work/mo'); sys.path.insert(0,'projects/reel17-website/board/work/src')
import numpy as np, json, os
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ThreadPoolExecutor
B='projects/reel17-website/board/'; M=B+'work/mo/'; Q=B+'work/src/'; S='/private/tmp/claude-501/s/606503624752/scratchpad/'
os.makedirs(M+'pt',exist_ok=True); BX=(460,470,860,922); K=1080/941
BASE={'A':M+'b03','B':M+'b04','C':M+'b05','D':Q+'S1-06-fin','E':M+'b07','F':M+'b03'}
# native px: mouth centre, mouth radii, eyes centres, eye radii
GEO={'A':((659,741),(66,37),((597,638),(716,638)),(48,29)),'B':((659,741),(84,40),((597,638),(716,638)),(48,29)),'C':((659,741),(66,37),((597,638),(716,638)),(48,29)),
     'F':((659,741),(66,37),((597,638),(716,638)),(48,29)),'D':((678,769),(74,41),((603,660),(747,660)),(56,34)),'E':((659,722),(72,41),((597,634),(718,630)),(48,27))}
def cells(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int); wh=a.min(2)>222
    def runs(m,mn):
        o=[];s=None
        for i,v in enumerate(list(m)+[True]):
            if not v and s is None: s=i
            elif v and s is not None:
                if i-s>mn: o.append((s,i))
                s=None
        return o
    c=runs(wh.mean(0)>.85,150); r=runs(wh.mean(1)>.85,150); assert len(c)==4 and len(r)==2,(p,c,r)
    return [im.crop((x0+2,y0+2,x1-2,y1-2)) for y0,y1 in r for x0,x1 in c]
def reg(base,cell,hide):
    """best scale and shift (native px of the 400x452 box)"""
    W,H=200,226; b=np.asarray(base.resize((200,226),Image.BOX)).astype(float).mean(2); m=np.ones((H,W)); m[:4]=m[-30:]=0; m[:,:4]=m[:,-4:]=0
    for (x0,y0,x1,y1) in hide: m[max(0,y0)//2:y1//2+1,max(0,x0)//2:x1//2+1]=0
    F=np.fft.rfft2; N=(H*2,W*2); best=None; w,h=cell.size
    def run(ss,rng):
        nonlocal best
        for sx in ss:
            for sy in rng(sx):
                cw,ch=round(W*sx),round(H*sy); c=np.zeros(N); r=np.asarray(cell.resize((cw,ch),3)).astype(float).mean(2); c[:ch,:cw]=r; o=np.zeros(N); o[:ch,:cw]=1
                Fm,Fb=F(m,N),F(m*b,N); FB2=F(m*b*b,N)
                g=lambda X,Y:np.fft.irfft2(X*np.conj(Y),N)
                n=g(Fm,F(o)); e=(g(FB2,F(o))-2*g(Fb,F(c))+g(Fm,F(c*c)))/np.maximum(n,1)
                e[n<.8*m.sum()]=1e9; i=np.unravel_index(e.argmin(),e.shape); dy,dx=[v if v<n_//2 else v-n_ for v,n_ in zip(i,N)]
                if best is None or e.min()<best[0]: best=(float(e.min()),sx,sy,dx*2,dy*2)
    run(np.arange(.92,1.1,.02),lambda s:(s-.02,s,s+.02)); _,sx,sy,_,_=best
    run(np.arange(sx-.015,sx+.016,.005),lambda s:np.arange(sy-.015,sy+.016,.005)); return best
def one(a):
    n,j,cell=a; base=Image.open(BASE[n]+'.png').convert('RGB'); g=GEO[n]; bx=base.crop(BX)
    lx=lambda c,r:(c[0]-r[0]-460,c[1]-r[1]-470,c[0]+r[0]-460,c[1]+r[1]-470)
    e,sx,sy,dx,dy=reg(bx,cell,[lx(g[0],g[1])]+([lx(c,g[3]) for c in g[2]] if j>5 and n!='F' else []))
    # draw straight at 1080 scale
    can=Image.new('RGB',(round(400*K),round(452*K))); can.paste(cell.resize((round(400*sx*K),round(452*sy*K)),3),(round(dx*K),round(dy*K))); c=np.asarray(can).astype(float)
    bb=np.asarray(base.resize((1080,1920),3).crop((round(460*K),round(470*K),round(460*K)+can.width,round(470*K)+can.height))).astype(float)
    k=Image.new('L',can.size,0); d=ImageDraw.Draw(k); ring=Image.new('L',can.size,0); dr=ImageDraw.Draw(ring)
    parts=[(g[0],g[1])] if j<6 or n=='F' else [(q,g[3]) for q in g[2]]
    for q,r in parts:
        b4=[v*K for v in lx(q,r)]; d.ellipse(b4,fill=255); dr.ellipse([b4[0]-6,b4[1]-6,b4[2]+6,b4[3]+6],fill=255)
    al=np.asarray(k.filter(ImageFilter.GaussianBlur(4))).astype(float); rg=(np.asarray(ring)>0)&(np.asarray(k)==0)
    sk=lambda x:(x[...,0]>205)&(x[...,1]>115)&(x[...,1]<x[...,0]*.76)&(x[...,2]<x[...,1]*.82)
    ok=rg&sk(c)&sk(bb); gain=np.median(bb[ok],0)/np.median(c[ok],0); sat=((c.max(2)-c.min(2))/np.maximum(c.max(2),1))[...,None]
    c=np.clip(c*(1+(gain-1)*np.clip((sat-.2)/.3,0,1)),0,255); res=float(np.abs(bb-c)[ok].mean())
    x0,y0,x1,y1=Image.fromarray((al>1).astype('uint8')*255).getbbox(); out=np.dstack([c,al])[y0:y1,x0:x1].astype('uint8')
    name=f'{n}-m{j}' if j<6 or n=='F' else f'{n}-'+('page' if n=='C' and j==6 else 'half' if j==6 else 'shut')
    Image.fromarray(out,'RGBA').save(M+f'pt/{name}.png'); return name,(round(460*K)+x0,round(470*K)+y0),(round(e,1),round(sx,3),round(sy,3),dx,dy),gain.round(3).tolist(),round(res,1)
if __name__=='__main__':
    ms=sys.argv[1] if len(sys.argv)>1 else 'ABCDE'
    jobs=[(n,j,c) for n in ms for j,c in enumerate(cells(M+f'm{n}.png' if n!='F' else B+'work/fix2/mA2.png'))]
    with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,jobs))
    P=json.load(open(M+'pt/pos.json')) if os.path.exists(M+'pt/pos.json') else {}
    for r in R: P[r[0]]=r[1]; print(*r)
    json.dump(P,open(M+'pt/pos.json','w'))
    o=Image.new('RGB',(8*240,len(ms)*300))
    for r,n in enumerate(ms):
        b=Image.open(BASE[n]+'.png').convert('RGB').resize((1080,1920),3)
        for i,s in enumerate([f'm{q}' for q in range(6)]+(['m6','m7'] if n=='F' else ['page','shut'] if n=='C' else ['half','shut'])):
            q=b.copy(); p=Image.open(M+f'pt/{n}-{s}.png'); q.paste(p,tuple(P[f'{n}-{s}']),p); o.paste(q.crop((560,600,960,1100)).resize((240,300),3),(i*240,r*300))
    o.save(S+'mouths.jpg',quality=93)
