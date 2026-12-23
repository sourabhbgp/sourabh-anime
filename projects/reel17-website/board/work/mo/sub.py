"""sub-pixel shift polish is not needed: patches are native px * 1.148; this file pastes soft features on turn and lean drawings"""
import sys; sys.path.insert(0,'projects/reel17-website/board/work/mo')
from patches import *
import feat as F
sk=lambda x:(x[...,0]>205)&(x[...,1]>115)&(x[...,1]<x[...,0]*.76)&(x[...,2]<x[...,1]*.82)
def paste(dst,src,s,X,Y,out,r=(140,122)):
    """src native head (659.6,636) -> scale s, centre X,Y (native) on dst; then local polish of the shift on the face"""
    d=np.asarray(Image.open(M+dst+'-raw.png').convert('RGB')).astype(float); im=Image.open(M+src+'.png').convert('RGB')
    best=None
    x0,x1,y0,y1=int(X-170*s),int(min(941,X+170*s)),int(Y-60*s),int(Y+175*s)
    m=np.ones((y1-y0,x1-x0)); cx,cy=X-x0,Y-y0; yy,xx=np.mgrid[0:y1-y0,0:x1-x0]; m[((xx-cx)/(r[0]*s*.86))**2+((yy-cy-14*s)/(r[1]*s*.9))**2<1]=0
    def tr(q,ax,ay): return im.transform((941,1672),Image.AFFINE,(1/q,0,659.6-ax/q,0,1/q,636-ay/q),Image.BICUBIC)
    for q in (s*.98,s*.99,s,s*1.01,s*1.02):
        a=np.asarray(tr(q,X,Y)).astype(float)
        for ddx in range(-14,15,2):
            for ddy in range(-14,15,2):
                c=a[y0-ddy:y1-ddy,x0-ddx:min(941,x1-ddx)]; w=c.shape[1]
                e=(np.abs(c-d[y0:y1,x0:x0+w]).mean(2)*m[:,:w]).sum()/m[:,:w].sum()
                if best is None or e<best[0]: best=(e,q,ddx,ddy)
    _,q,dx,dy=best; a=np.asarray(tr(q,X+dx,Y+dy)).astype(float); k=Image.new('L',(941,1672),0); X2,Y2=X+dx,Y+dy
    ImageDraw.Draw(k).ellipse((X2-r[0]*q,Y2-88*q,X2+r[0]*q,Y2+(r[1]+22)*q),fill=255); k=np.asarray(k.filter(ImageFilter.GaussianBlur(5))).astype(float)/255
    z=(k>.5)&sk(a)&sk(d); g=np.median(d[z],0)/np.median(a[z],0); sat=((a.max(2)-a.min(2))/np.maximum(a.max(2),1))[...,None]; a=np.clip(a*(1+(g-1)*np.clip((sat-.2)/.3,0,1)),0,255)
    k=k*(a[...,1]-np.maximum(a[...,0],a[...,2])<60); k=k[...,None]
    Image.fromarray((d*(1-k)+a*k).astype('uint8')).save(M+out+'.png'); return dst,[round(float(v),3) for v in best],g.round(3).tolist()
k0=941/1080
J=[('t7','b03c',1.0,659.6,636,'bt7')]+[(n,'b05',1+t*(414/350-1),(757+t*18)*k0,(730+t*27)*k0,'b'+n) for n,t in (('l1',.25),('l2',.55),('l3',.82))]
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda j:paste(*j),J): print(*r)
    o=Image.new('RGB',(8*250,600))
    for i,(d,_,s,X,Y,b) in enumerate(J):
        for q,n in enumerate((d+'-raw',b)): o.paste(Image.open(M+n+'.png').convert('RGB').crop((int(X-200),int(Y-200),int(X+200),int(Y+280))).resize((250,300),3),(i*500+q*250,0))
    for i,n in enumerate(('t3','t3b','t4','t5','t6')): o.paste(Image.open(M+n+'-raw.png').convert('RGB').crop((420,440,900,860)).resize((343,300),3),(i*343,300))
    o.save(S+'soft.jpg',quality=93)
