"""A6 layers: him (no bags), Mummy, bag L, bag R, fist patches. Saved to layers.npz (premultiplied, 1188x2111)."""
import sys; sys.path.insert(0,'anim')
from figlib import *
D='anim/A6/'; k=KW/941; g=lambda n: fitkey(load(up(D+n+'.png')))
yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
key=g('key')
def mask_reg(a,al0): return affine_to(key,a,al0)
gr=g('raw/green'); q0=matte2(gr)[...,3]>200; gr=mask_reg(gr,(nd.binary_dilation(q0,iterations=2)).astype(np.float32)); qg=matte2(gr)
nb=g('raw/nobag'); n0=matte2(nb)[...,3]>200; box=n0&~((ky>860)&((kx>130)&(kx<390)|(kx>670)))
nb=mask_reg(nb,box.astype(np.float32)); qn=matte2(nb)
print('him diff',np.abs(key-nb)[box&(qg[...,3]>250)].mean(),np.abs(key-gr)[qg[...,3]>250].mean())
Ag,An=qg[...,3],qn[...,3]
diff=nd.gaussian_filter(np.abs(key-nb).max(2),1.2)
lum=key.max(2)
bz={'L':(kx>140)&(kx<392)&(ky>895)&(ky<1340),'R':(kx>668)&(kx<915)&(ky>895)&(ky<1340)}
bags={}
for n,z in bz.items():
    m=z&(Ag>128)&((An<128)|((diff>38)))
    m=nd.binary_opening(m,iterations=3); lab,c=nd.label(m); sz=nd.sum(m,lab,range(1,c+1)); m=nd.binary_dilation(np.isin(lab,[i+1 for i,v in enumerate(sz) if v>2500]),iterations=2)&z&(Ag>60); m=nd.binary_fill_holes(m)
    bags[n]=m
bm=bags['L']|bags['R']
Image.fromarray((np.dstack([bags['L'],bm,bags['R']])*255).astype(np.uint8)).save('/private/tmp/claude-501/s/795538347887/scratchpad/bm.png')
soft=lambda m:nd.gaussian_filter(m.astype(np.float32),.9)
np.savez('/private/tmp/claude-501/s/795538347887/scratchpad/a6.npz',key=key,gr=qg,nb=qn,L=bags['L'],R=bags['R'])
v=key*.5; v[bags['L']]+=[0,120,0]; v[bags['R']]+=[0,0,120]
Image.fromarray(np.clip(v,0,255).astype(np.uint8)).crop((150,1050,1188,1850)).save('/private/tmp/claude-501/s/795538347887/scratchpad/bm.png')
disk=lambda r: (np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r)
for n in bags:
    b=bags[n]; o=nd.binary_opening(b,disk(13)); top=b&(ky<1040); b=nd.binary_dilation(o|nd.binary_opening(top,disk(3))&(ky<1030),disk(1))&(Ag>60); lab,c=nd.label(b); sz=nd.sum(b,lab,range(1,c+1)); bags[n]=lab==1+int(np.argmax(sz))
bm=bags['L']|bags['R']; B={n:soft(bags[n]) for n in bags}
# bag layers
edge=lambda a,al:np.where(al[...,None]<250,a[...,:3],key)
rgb=edge(qg,Ag)
bl={n:premul(np.dstack([rgb,np.minimum(B[n]*255,Ag)])) for n in bags}
cov=nd.binary_dilation(bm,disk(2)).astype(np.float32); cov=nd.gaussian_filter(cov,.8)[...,None]
cov=cov*np.where((ky<985)[...,None],0,1) if False else cov
ppl=premul(np.dstack([rgb,Ag]))*(1-cov)+premul(np.dstack([qn[...,:3],An]))*cov
mum=(kx<236)&((kx<215)|(ky>700)); mz=nd.binary_fill_holes(mum)
# split Mummy / him at the gap: her hand ends x 226, the tied ends of his bag start x 233
cut=np.where(ky<960,229,np.where(ky<1400,262,250)); M=(kx<cut)
mu=ppl*M[...,None]; hi=ppl*(~M)[...,None]
fz=np.zeros((KH,KW),bool)
for x0,x1 in ((262,332),(730,800)): fz|=(kx>x0)&(kx<x1)&(ky>900)&(ky<992)
fist=hi*(soft(fz&~bm)[...,None])
pl=g('raw/plate'); hidden=Ag>40; pl=affine_to(key,pl,(~nd.binary_dilation(hidden,iterations=12)).astype(np.float32))
vis=~nd.binary_dilation(hidden,iterations=8)
low=lambda a,m,s:nd.gaussian_filter(a*m[...,None],(s,s,0))/(nd.gaussian_filter(m.astype(np.float32),s)[...,None]+1e-3)
tone=low(key-pl,vis.astype(np.float32),30); w=nd.gaussian_filter(vis.astype(np.float32),30)[...,None]; pl2=np.clip(pl+tone*np.clip(w*3,0,1),0,255)
bagz=nd.maximum_filter((bm*255).astype(np.uint8),61)>0; body=nd.binary_dilation(hidden&~bm,disk(6))|(nd.binary_dilation(hidden&~bm,disk(14))&(ky<1390)); hide=nd.gaussian_filter((bagz|body).astype(np.float32),3)[...,None]
bg=key*(1-hide)+pl2*hide
np.savez('anim/A6/layers.npz',**{n:np.clip(v+.5,0,255).astype(np.uint8) for n,v in dict(mu=mu,hi=hi,fist=fist,L=bl["L"],R=bl["R"],bg=bg).items()})
P=lambda p,c=(200,60,200):np.clip(p[...,:3]+np.array(c)*(1-p[...,3:]/255),0,255).astype(np.uint8)
sh=np.hstack([P(mu),P(hi),P(bl['L']+bl['R']),P(fist),bg.astype(np.uint8)]); Image.fromarray(sh).resize((2000,int(2000*sh.shape[0]/sh.shape[1]))).save('/private/tmp/claude-501/s/795538347887/scratchpad/l.png')
