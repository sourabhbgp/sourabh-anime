"""Fix round 1: TOP poses as layers. Per pose ONE figure layer (RGBA) + ONE shadow map (multiply):
 colours = the input image (base body from the ONE kneeling drawing, plate sprites at one size) with the pose drawing pasted
 only where the arms are now (model's arms-only cut-out mask) and where the rest arms were (the base's own arm mask);
 alpha = the base body outline + the arms + the held plates. Nothing of the mat is in the layer.
 shadow = base body shadow x held-plate shadow x the arms' shadow (low-frequency ratio of the drawing to its input).
usage: assemble.py   (writes video/s1-prod/s1-03|05|16/assets)"""
import sys, os, shutil; sys.path.insert(0,'prod/cuts/G1'); sys.path.insert(0,'prod/cuts/G1/r2'); from base2 import *
AB=(600,220,1560,700)
POSE_IN={'K1':'K1','a1':'a1','a2':'a2','c':'c','K2':'c','d1':'c','d2':'d2','K3':'K3','e1':'e1','K4':'K4','w1':'S05','w2':'S05','w3':'S05','h1':'S16','g3':'S16','g4':'g4','g5':'g5'}
CUTS={'s1-03':['K1','a1','a2','c','K2','d1','d2','K3','e1','K4'],'s1-05':['w1','w2','w3','base'],'s1-16':['base','w3','h1','g3','g4','g5']}
H0=chroma_mask(O+'chroma/base.png',build_input('K4')); H0=np.clip(ndi.gaussian_filter(ndi.binary_dilation(H0>0.3,iterations=5).astype(np.float32),2.5),0,1)*(MF>0.5)
os.makedirs(O+'work',exist_ok=True); L={}
XLAP=prep(N,O+'K4.png',STATIC,'lap')
_b=figure(N); _mar=(_b[...,0]>26)&(_b[...,0]<160)&(_b[...,0]>1.5*_b[...,1])&(_b[...,2]>0.33*_b[...,0]); H0=H0*(1-np.clip(ndi.gaussian_filter(ndi.binary_opening(_mar,iterations=1).astype(np.float32),1.0),0,1))   # fix round 2 (R3): the base's arm mask spilled onto her maroon sleeve; the lap fill must never replace sleeve (that put mat inside g4's sleeve)
          # ONE drawing fills the lap where the resting hands were, in every pose (no patch changing per pose)

def paint_gaps(X,I,m0,m):
    """pixels added to the arm mask by hole filling / bridging where the pose drawing only shows mat (same as its input):
    painted with the nearest pixel of the drawn arm or sleeve, so no mat is ever inside the layer"""
    add=m&~m0&(dm(X,I,2.0)<16)
    if not add.any(): return X
    idx=ndi.distance_transform_edt(~ndi.binary_erosion(m0,iterations=2),return_distances=False,return_indices=True)
    Y=X.copy(); Y[add]=X[idx[0][add],idx[1][add]]; return Y
def sleeve(X,I,arm):
    # a reaching arm takes its dark maroon sleeve with it: the sleeve of the pose drawing, next to the arm, joins the arm to the body
    r,g,b=X[...,0],X[...,1],X[...,2]; maroon=(r>26)&(r<160)&(r>1.5*g)&(b>0.33*r)       # incl. the sleeve's darkest shade (fix round 2, R3)
    near=ndi.binary_dilation(arm>0.5,iterations=55); m=maroon&near&(dm(X,I,2.0)>18)
    m=ndi.binary_opening(m,iterations=1); m=ndi.binary_closing(np.pad(m|(arm>0.5),12),iterations=6)[12:-12,12:-12]; a0=arm>0.5; m=a0|(ndi.binary_opening(m&~a0,iterations=3)&ndi.binary_dilation((MF>0.5),iterations=45))|(m&ndi.binary_dilation(a0,iterations=3))   # sleeve pieces must be solid: no thin streaks
    m=ndi.binary_fill_holes(ndi.binary_closing(np.pad(m|(MF>0.5),16),iterations=9)[16:-16,16:-16]&ndi.binary_dilation(m,iterations=10))&~(MF>0.5)|m
    sl=m&~ndi.binary_dilation(a0,iterations=3); lab,k=ndi.label(sl); tb=np.unique(lab[ndi.binary_dilation(MF>0.5,iterations=8)&sl]); m=m&~(sl&~np.isin(lab,tb[tb>0]))   # a sleeve piece must touch her body: no dark scraps beside a hand
    lab,k=ndi.label(m); keep=np.unique(lab[(arm>0.5)]); m=np.isin(lab,keep[keep>0])       # only pieces joined to an arm
    m0=m.copy(); m=ndi.binary_fill_holes(m); m=ndi.binary_fill_holes(m|(MF>0.5))&~(MF>0.5)|m; X[:]=paint_gaps(X,I,m0,m)                                        # fix round 2 (R3): no hole between arm, sleeve and body
    return np.clip(ndi.gaussian_filter(m.astype(np.float32),0.8),0,1)
def pose(k):
    if k=='base': return build_input('K4')*0+figure(N),MF,SF,N
    ik=POSE_IN[k]; I=build_input(ik); R=IN[ik][0]; X=prep(N,O+k+'.png',STATIC,k)
    arm=chroma_mask(O+'chroma/%s.png'%k,X); ha,SP=held_alpha_shadow(ik)
    arm=sleeve(X,I,arm); C=mix(mix(I,XLAP,H0),X,arm); alpha=np.maximum(np.maximum(MF,arm),ha)
    SA=shadowmap(X,I,alpha,reach=70); S=SF*SP*SA
    d=dm(X,I)*(1-np.maximum(alpha,H0)); print(k,'arm px',int((arm>.5).sum()),'| drawing vs its input outside the layer: mean %.2f, p99.9 %.1f'%(d[AB[1]:AB[3],AB[0]:AB[2]].mean(),np.percentile(d[AB[1]:AB[3],AB[0]:AB[2]],99.9)))
    return C,alpha,S,R
for k in sorted(set(sum(CUTS.values(),[]))): L[k]=pose(k)
for cut,ks in CUTS.items():
    A='video/s1-prod/%s/assets/'%cut; os.makedirs(A,exist_ok=True)
    for f in os.listdir(A):
        if f.startswith('amma-') or f.startswith('sh-'): os.remove(A+f)
    for k in ks:
        C,al,S,R=L[k]; save_rgba1x_up(mix(R*S[...,None],C,al),al,AB,O+'work/'+k,A+'amma-%s.png'%k); save_shadow(S,AB,A+'sh-%s.png'%k)
    for i in range(4): shutil.copy('video/s1-prod/s1-06/assets/steam-%d.png'%i,A)
# plates and set-plate discs (2x)
def plate2x(img,name,dsts):
    save(img,O+'work/%s-1x.png'%name); up2(O+'work/%s-1x.png'%name,O+'work/%s-2x.png'%name)
    for d in dsts: jpg(O+'work/%s-2x.png'%name,d)
DB=lambda c:(c[0]-130,c[1]-130,c[0]+130,c[1]+130)
plate2x(N,'N',['video/s1-prod/s1-03/assets/plate.jpg']); plate2x(RH,'RH',['video/s1-prod/s1-05/assets/plate.jpg']); plate2x(RCb,'RCb',['video/s1-prod/s1-16/assets/plate.jpg'])
save(RAB,O+'work/RAB-1x.png'); up2(O+'work/RAB-1x.png',O+'work/RAB-2x.png'); save(RC,O+'work/RC-1x.png'); up2(O+'work/RC-1x.png',O+'work/RC-2x.png')
rgba(O+'work/RAB-2x.png',disc(PA),DB(PA),'video/s1-prod/s1-03/assets/pa.png'); rgba(O+'work/RAB-2x.png',disc(PB),DB(PB),'video/s1-prod/s1-03/assets/pb.png')
rgba(O+'work/RC-2x.png',disc(PA),DB(PA),'video/s1-prod/s1-16/assets/pa.png')
json.dump({'AB':[2*v for v in AB],'PA':[2*DB(PA)[0],2*DB(PA)[1],520,520],'PB':[2*DB(PB)[0],2*DB(PB)[1],520,520]},open(O+'work/boxes.json','w'))
# check sheet: every pose over its state, and its layer on magenta
ks=list(L); x0,y0,x1,y1=AB; w,h=(x1-x0)//2,(y1-y0)//2; cs=Image.new('RGB',(4*w,(len(ks)+1)//2*h))
for i,k in enumerate(ks):
    C,al,S,R=L[k]; F=mix(R*S[...,None],C,al); mg=np.zeros_like(N); mg[...,0]=255; mg[...,2]=255
    cs.paste(Image.fromarray(np.clip(F,0,255).astype(np.uint8)).crop(AB).resize((w,h)),((i%2)*2*w,(i//2)*h)); cs.paste(Image.fromarray(np.clip(mix(mg,C,al),0,255).astype(np.uint8)).crop(AB).resize((w,h)),((i%2)*2*w+w,(i//2)*h))
cs.save(O+'check-poses.jpg',quality=88); print('poses',ks)
