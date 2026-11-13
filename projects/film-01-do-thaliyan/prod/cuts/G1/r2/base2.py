"""Fix round 1 base for the TOP camera. ONE drawing of her kneeling on her mat (TOP-KNEEL), cut to the figure outline, placed
36 px toward the door (whole figure; her knees then clear her plate) on the TOP-N master with her shadow as a multiply map.
Plate sprites at ONE size (cut from TOP-PL / TOP-PRE / TOP-COLD). Writes the INPUT images for the arm edits: the base with the
plates of that moment already in place at their exact size and spot, so the model only draws arms."""
import sys, os; sys.path.insert(0,'prod/cuts/G1'); from top_common import *
O=G+'r2/'; DX=36
X=prep(N,O+'TOP-KNEEL.png',STATIC,'kneel'); M=figmask(X,N,inbox=shape('r',(980,236,1560,700)),near=30); S=shadowmap(X,N,M)
sh=lambda a: np.roll(a,DX,1)
FIG,MF,SF=sh(X),sh(M),sh(S)
PL=prep(N,G+'TOP-PL.png',STATIC,'pl'); PRE=prep(N,G+'TOP-PRE.png',STATIC,'pre'); COLD=prep(N,G+'TOP-COLD.png',STATIC,'cold')
RP=104
def sprite(src,c):      # the plate alone (rim included, no contact shadow): 2*RP+8 square RGB + alpha
    x0,y0=c[0]-RP-4,c[1]-RP-4; n=2*RP+8; yy,xx=np.mgrid[0:n,0:n]; a=np.clip((RP-np.hypot(xx-n/2+.5,yy-n/2+.5))/1.5+0.5,0,1)
    return src[y0:y0+n,x0:x0+n].copy(),a.astype(np.float32)
SPR={'A':sprite(PL,PA),'B':sprite(PL,PB),'Bpre':sprite(PRE,PB),'Ac':sprite(COLD,PA),'Bc':sprite(COLD,PB)}
np.savez_compressed(O+'base.npz',FIG=FIG,MF=MF,SF=SF,**{'spr_'+k:np.dstack([v[0],v[1]*255]) for k,v in SPR.items()})
def put(img,key,c,lift=0):
    """paste a plate sprite centred at c; lift>0 = held in the air: a soft shadow offset down-left under it, none of its own"""
    rgb,a=SPR[key]; n=rgb.shape[0]; out=img.copy()
    if lift:
        m=np.zeros(img.shape[:2],np.float32); x0,y0=int(c[0]-n/2-lift*0.7),int(c[1]-n/2+lift); m[y0:y0+n,x0:x0+n]=a; m=ndi.gaussian_filter(m,4+lift*0.5)
        out=out*(1-0.42*m[...,None])
    x0,y0=int(c[0]-n/2),int(c[1]-n/2); out[y0:y0+n,x0:x0+n]=out[y0:y0+n,x0:x0+n]*(1-a[...,None])+rgb*a[...,None]; return out
def setdown(img,src,c): return mix(img,src,disc(c))          # a plate standing on its mat, with its own contact shadow, from its drawing
def figure(img): return mix(img*SF[...,None],FIG,MF)
B0=(1068,548)                                   # his plate held against her left knee, over her mat
RA=setdown(N,PL,PA); RAB=setdown(RA,PRE,PB); RH=setdown(setdown(N,PL,PA),PL,PB); RC=setdown(setdown(N,COLD,PA),COLD,PB); RCb=setdown(N,COLD,PB)
# per input: the state under her, and the plates she holds (sprite, centre, lift). Held plates sit OVER her: pasted after the figure
IN={'K1':(N,[('Bpre',B0,10),('A',(1000,352),12)]),'a1':(N,[('Bpre',B0,10),('A',(975,358),7)]),'a2':(N,[('Bpre',B0,10),('A',(958,362),3)]),
    'c':(RA,[('Bpre',B0,10)]),'d2':(RA,[('Bpre',(965,532),14)]),'K3':(RA,[('Bpre',(850,516),12)]),'e1':(RA,[('Bpre',(742,505),5)]),
    'K4':(RAB,[]),'S05':(RH,[]),'S16':(RC,[]),'g4':(RCb,[('Ac',(972,368),6)]),'g5':(RCb,[('Ac',(992,372),12)])}
def build_input(k):
    R,held=IN[k]; im=figure(R)
    for key,c,lift in held: im=put(im,key,c,lift)
    return im
def held_alpha_shadow(k):
    # union of the held plates' discs, and their shadow factor (same numbers as put())
    a=np.zeros(N.shape[:2],np.float32); S=np.ones(N.shape[:2],np.float32)
    for key,c,lift in IN[k][1]:
        sa=SPR[key][1]; n=sa.shape[0]; x0,y0=int(c[0]-n/2),int(c[1]-n/2); a[y0:y0+n,x0:x0+n]=np.maximum(a[y0:y0+n,x0:x0+n],sa)
        m=np.zeros_like(a); x0,y0=int(c[0]-n/2-lift*0.7),int(c[1]-n/2+lift); m[y0:y0+n,x0:x0+n]=sa; S*=1-0.42*ndi.gaussian_filter(m,4+lift*0.5)
    return a,S
if __name__=='__main__':
    I={k:build_input(k) for k in IN}; I['K2']=I['c']; I['d1']=I['c']
    for k,v in I.items(): save(v,O+'in-%s.png'%k)
    ks=['K1','a2','c','d2','K3','e1','K4','g5']; cs=Image.new('RGB',(2*560,4*300))
    for i,k in enumerate(ks): cs.paste(Image.fromarray(np.clip(I[k],0,255).astype(np.uint8)).crop((540,200,1660,800)).resize((560,300)),((i%2)*560,(i//2)*300))
    cs.save(O+'check-inputs.jpg',quality=90)
