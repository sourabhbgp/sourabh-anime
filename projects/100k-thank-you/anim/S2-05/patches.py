"""wind patches for S2-05: hair, jacket hem, bag knots. Builds full-figure top layers (key-hd px) for 8 x phases, saved as npz crops."""
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0])
import os; os.chdir(__file__.rsplit('/',3)[0])
from fxb import *; import cv2
D='anim/S2-05/'; R=D+'raw/'; k=KW/941
g=fitkey(load(up(R+'green.png'))); B=matte(g); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); yy/=k; xx/=k
def rect(x0,y0,x1,y1,f=3):
    return np.clip((xx-x0)/f,0,1)*np.clip((x1-xx)/f,0,1)*np.clip((yy-y0)/f,0,1)*np.clip((y1-yy)/f,0,1)
def cells(name,crop,idx,regbox):
    sh=load(R+name+'.png'); lockb=None; x0,y0,x1,y1=crop; out=[]
    for i in idx:
        c=sh[(i//4)*470+1+(i//4):(i//4+1)*470-1, (i%4)*418+1:(i%4+1)*418-1]
        tw,th=int((x1-x0)*k),int((y1-y0)*k); best=lockb
        for s in ([lockb[1]] if lockb else (.93,.945,.96,.975,.985,.995,1,1.005,1.01,1.015,1.025)):
            a=cv2.resize(c,(int(tw*s),int(th*s)),interpolation=cv2.INTER_AREA)
            can=np.zeros((KH,KW,3),np.float32); can[...,1]=255; ox,oy=int(x0*k),int(y0*k); can[oy:oy+a.shape[0],ox:ox+a.shape[1]]=a
            bx0,by0,bx1,by1=[int(v*k) for v in regbox]; p=12
            gr=lambda z:cv2.cvtColor(np.clip(z,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
            r=cv2.matchTemplate(gr(can)[by0-p:by1+p,bx0-p:bx1+p],gr(g)[by0:by1,bx0:bx1],cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
            if lockb: best=(v,s,lockb[2],lockb[3],can)
            elif best is None or v>best[0]: best=(v,s,l[0]-p,l[1]-p,can)
        v,s,dx,dy,can=best; lockb=best if name=='hem8' else None; print(name,i,round(v,3),s,dx,dy)
        M=np.float32([[1,0,-dx],[0,1,-dy]]); can=cv2.warpAffine(can,M,(KW,KH),borderValue=(0,255,0)); out.append(matte(can))
    return out
hair=cells('hair8',(340,385,545,615),range(8),(385,500,500,600))
hem=cells('hem8',(320,690,580,982),range(8),(338,845,552,938))
kl=cells('knots8',(195,950,345,1119),range(4),(205,1040,335,1112))
kr=cells('knots8',(455,530,605,699),range(4,8),(470,635,590,695))
zh=rect(345,392,540,552,4)*np.clip(1-((np.abs(xx-393)<14)|(np.abs(xx-497)<14))*(yy>515),0,1)
zm=rect(322,862,563,941,5); zl=rect(199,978,345,1034,3); zr=rect(462,560,603,626,3)*np.clip((yy-572+np.clip((xx-492)/2,0,14))/3,0,1)
PB=premul(B); out={}
def save(n,base,z,ls):
    for i,l in enumerate(ls):
        m=z[...,None]; p=premul(l)*m+base*(1-m); ys,xs=np.where(z>0); b=(ys.min(),ys.max()+1,xs.min(),xs.max()+1); out[f'{n}{i}']=p[b[0]:b[1],b[2]:b[3]].astype(np.float32); out[n+'b']=np.array(b)
save('hair',PB,zh,hair); save('hem',PB,zm,hem); save('kl',PB,zl,kl); save('kr',PB,zr,kr)
np.savez(D+'patches.npz',**out)
ims=[]
for i in range(8):
    p=PB.copy()
    for n,j in (('hair',i),('hem',i),('kl',i%4),('kr',i%4)):
        b=out[n+'b']; p[b[0]:b[1],b[2]:b[3]]=out[f'{n}{j}']
    f=p[...,:3]+np.array([215,180,140])*(1-p[...,3:]/255); ims.append(Image.fromarray(np.clip(f,0,255).astype(np.uint8)).crop((230,480,800,1350)))
s=Image.new('RGB',(570*4,870*2)); [s.paste(m,((i%4)*570,(i//4)*870)) for i,m in enumerate(ims)]; s.save(D+'patches.png')
