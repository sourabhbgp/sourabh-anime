"""S6 fix2 round 2 (Sourabh: 'make sad not sleepy'): eyes, brows and mouth from the approved expression cell
chars/expr-cells/mirrored/4-holding-back-hurt.png (face turned picture-left like hers), two-point similarity
(cell eye centres -> her eye centres), mouth by its own centre with the same rotation, graded to the dark frame by a
per-channel gain map (normalized convolution over the skin around the features), feathered masks.
Base: new/rejected/s6a-dark-eyesclosed.png. Usage: paste_cell.py OUT [dx_brow]"""
import numpy as np, sys, math
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
OUT=sys.argv[1]
base=np.asarray(Image.open('new/rejected/s6a-dark-eyesclosed.png').convert('RGB'),float)/255
cell=Image.open('../chars/expr-cells/mirrored/4-holding-back-hurt.png').convert('RGB')
H,W=base.shape[:2]
def sim(c1,c2,t1,t2,scale_override=None):
    vc=np.subtract(c2,c1); vt=np.subtract(t2,t1)
    s=np.hypot(*vt)/np.hypot(*vc) if scale_override is None else scale_override
    a=math.atan2(vt[1],vt[0])-math.atan2(vc[1],vc[0])
    return s,a
def warp(img, s, a, csrc, tdst):
    # forward: t = s*R(a)*(c - csrc) + tdst ; PIL needs inverse: c = R(-a)/s*(t - tdst) + csrc
    ca,sa=math.cos(a),math.sin(a)
    A=ca/s; B=sa/s; D=-sa/s; E=ca/s
    C=csrc[0]-A*tdst[0]-B*tdst[1]; F=csrc[1]-D*tdst[0]-E*tdst[1]
    return img.transform((W,H),Image.AFFINE,(A,B,C,D,E,F),resample=Image.BICUBIC)
def fwd(p,s,a,csrc,tdst):
    ca,sa=math.cos(a),math.sin(a); x,y=p[0]-csrc[0],p[1]-csrc[1]
    return (s*(ca*x-sa*y)+tdst[0], s*(sa*x+ca*y)+tdst[1])
CE1,CE2=(208,144),(277,156); TE1,TE2=(1168,466),(1238,432)
s,a=sim(CE1,CE2,TE1,TE2)
print('eyes scale %.3f rot %.1f deg'%(s,math.degrees(a)))
eyes=np.asarray(warp(cell,s,a,CE1,TE1),float)/255
CM,TM=(219,212),(1237,507)
mouth=np.asarray(warp(cell,1.0,a,CM,TM),float)/255
def poly_mask(polys):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for p in polys: d.polygon(p,fill=255)
    return np.asarray(m,float)/255
def ell_pts(cx,cy,rx,ry,n=40): return [(cx+rx*math.cos(2*math.pi*k/n),cy+ry*math.sin(2*math.pi*k/n)) for k in range(n)]
# feature regions in CELL coords (eye+brow per side, kept off the face contour at x<188 and the hair)
cell_eyes=[ell_pts(212,131,23,27), ell_pts(281,140,33,26)]
cell_mouth=[ell_pts(219,212,27,15)]
new_eyes=poly_mask([[fwd(p,s,a,CE1,TE1) for p in poly] for poly in cell_eyes])
new_mouth=poly_mask([[fwd(p,1.0,a,CM,TM) for p in poly] for poly in cell_mouth])
# 1) erase the old features (closed lids + socket arcs, old brows with their tick strokes, old mouth) with a harmonic
#    skin fill from the surrounding skin, so nothing of them ghosts through the feathered paste
def thick(p0,p1,w,n=12):
    (x0,y0),(x1,y1)=p0,p1; L=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/L*w/2,(x1-x0)/L*w/2
    return [(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)]
erase=poly_mask([ell_pts(1168,463,22,19), ell_pts(1238,429,24,17), ell_pts(1237,507,24,13),
                 thick((1131,452),(1150,430),13), thick((1148,432),(1166,417),12),
                 thick((1180,409),(1214,401),11), thick((1212,401),(1242,405),12)])
er=gaussian_filter(erase,1.2)>0.05
er[:, :1134]=False                     # stop 2 px short of the hairline at the left brow's outer end
y0,y1,x0,x1=380,540,1110,1280
fill=base[y0:y1,x0:x1].copy(); m=er[y0:y1,x0:x1]
L=fill.mean(-1); skin=(~m)&(L>0.30)    # known skin only: hair and lines never feed the fill
w=(skin|m).astype(float)               # unknown pixels average over skin + unknown neighbours (hair = no-flux)
for c in range(3):
    ch=fill[...,c].copy()
    init=gaussian_filter(np.where(skin,ch,0),8)/np.maximum(gaussian_filter(skin*1.0,8),1e-3)
    ch[m]=init[m]
    for _ in range(2500):
        num=sum(np.roll(ch*w,k,ax) for k in (1,-1) for ax in (0,1)); den=sum(np.roll(w,k,ax) for k in (1,-1) for ax in (0,1))
        ch[m]=(num/np.maximum(den,1e-6))[m]
    fill[...,c]=ch
base=base.copy(); base[y0:y1,x0:x1]=fill
Image.fromarray((base*255+.5).astype(np.uint8)).save(OUT.replace('.png','-erased.png'))
m_eyes=np.clip(gaussian_filter(new_eyes,2.5),0,1)
m_mouth=np.clip(gaussian_filter(new_mouth,2.0),0,1)
# grade: gain map from skin around the features (target skin vs warped cell skin)
face=poly_mask([ell_pts(1205,465,105,85)])
def gain(src, feat):
    excl=gaussian_filter(feat,6)>0.02
    M=face*(~excl)
    sg=22
    G=np.stack([gaussian_filter(base[...,c]*M,sg)/(gaussian_filter(src[...,c]*M,sg)+1e-4) for c in range(3)],-1)
    Mb=gaussian_filter(M,sg)[...,None]; G=np.where(Mb>0.002,G,1.0)
    return np.clip(G,0.2,1.5)
fe=np.maximum(m_eyes>0.01,0)*1.0; fm=(m_mouth>0.01)*1.0
pe=np.clip(eyes*gain(eyes,fe),0,1); pm=np.clip(mouth*gain(mouth,fm),0,1)
out=base*(1-m_eyes[...,None])+pe*m_eyes[...,None]
out=out*(1-m_mouth[...,None])+pm*m_mouth[...,None]
Image.fromarray((out*255+.5).astype(np.uint8)).save(OUT)
