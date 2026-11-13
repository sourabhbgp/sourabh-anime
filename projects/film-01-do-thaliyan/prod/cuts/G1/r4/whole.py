"""Fix round 3 (re-check 2: R4, R5): the three lean frames (S1-03 e1, K4; S1-05 w1) are each ONE whole-figure drawing, cut with ONE
whole-figure mask from the model. No separate arm layer, no join. K4 = r3/K4.png (in-place edit of the lean base). e1 and w1 are
in-place edits of that K4 picture (forearms and hands only), so body and saree are the same in all three.
usage: whole.py inputs | whole.py assemble"""
import sys, os; sys.path.insert(0,'prod/cuts/G1'); sys.path.insert(0,'prod/cuts/G1/r2'); from base2 import *
O3=G+'r3/'; O4=G+'r4/'; AB=(600,220,1560,700)
XK=prep(N,O3+'K4.png',STATIC,'K4'); MK=chroma_mask(O4+'fig-K4.png',XK,minsize=2000)
E1=(742,505)
# fix round 4 (R6): the lean drawings carry a ghosted lower foot (the round-2 input had a half-transparent foot, and the model drew
# what it saw). Her knees and feet do not move between the upright base and the lean pose, so BOTH FEET are taken from the base
# drawing: its own pixels and its own outline, in the feet box only. No new image.
_r,_g,_b=FIG[...,0],FIG[...,1],FIG[...,2]; _skin=(_r>120)&(_g>70)&(_b<0.60*_r)&(_g<0.80*_r)&(MF>0.5)&(shape('r',(1438,360,1520,490))>0.5)
_skin=ndi.binary_opening(_skin,iterations=1); _lab,_k=ndi.label(_skin); _sz=ndi.sum(_skin,_lab,range(1,_k+1)); _skin=np.isin(_lab,1+np.where(_sz>250)[0])
FOOT=ndi.binary_fill_holes(ndi.binary_closing(_skin,iterations=3)); FOOT=ndi.binary_dilation(FOOT,iterations=2)&(MF>0.5)       # skin + its ink outline
FOOT=np.clip(ndi.gaussian_filter(FOOT.astype(np.float32),0.8),0,1)
def feet(X,M): return mix(X,FIG,FOOT),np.maximum(M,FOOT*MF)
XK,MK=feet(XK,MK); SK=shadowmap(XK,RAB,MK)
def under(R,key=None,c=None,lift=0):
    im=R.copy()
    if key: im=put(im,key,c,lift)                 # the held plate lies UNDER her hands
    return mix(im*SK[...,None],XK,MK)
if sys.argv[1]=='inputs':
    save(under(RA,'Bpre',E1,5),O4+'in-e1.png'); save(under(RH),O4+'in-w1.png')
else:
    os.makedirs(O4+'work',exist_ok=True); CHK=[]
    def lay(k,X,M,R,cut,plate=None):
        # the layer: (held plate sprite under) the whole figure; shadow = low-frequency ratio of the drawing to its state
        ref=put(R,*plate) if plate else R
        S=shadowmap(X,ref,M)
        if plate:
            key,c,lift=plate; sa=SPR[key][1]; n=sa.shape[0]; pa=np.zeros(N.shape[:2],np.float32); x0,y0=int(c[0]-n/2),int(c[1]-n/2); pa[y0:y0+n,x0:x0+n]=sa
            m=np.zeros_like(pa); x0,y0=int(c[0]-n/2-lift*0.7),int(c[1]-n/2+lift); m[y0:y0+n,x0:x0+n]=sa; S=S*(1-0.42*ndi.gaussian_filter(m,4+lift*0.5))
            C=mix(put(R,key,c,0),X,M); al=np.maximum(M,pa)
        else: C=X; al=M
        A='video/s1-prod/%s/assets/'%cut; F=mix(R*S[...,None],C,al)
        save_rgba1x_up(F,al,AB,O4+'work/'+k,A+'amma-%s.png'%k); save_shadow(S,AB,A+'sh-%s.png'%k); CHK.append(F[220:700,600:1560])
        d=dm(X,XK,2.0)*MK*M; print(k,'figure px',int((M>.5).sum()),'| body vs the K4 drawing inside both figures, right of x=1100: mean %.1f'%d[:,1100:][(MK*M)[:,1100:]>0.5].mean())
    print('feet px from the base',int((FOOT>0.5).sum())); lay('K4',XK,MK,RAB,'s1-03')
    X=prep(N,O4+'e1.png',STATIC,'e1'); X,M=feet(X,chroma_mask(O4+'fig-e1.png',X,minsize=2000)); lay('e1',X,M,RA,'s1-03',('Bpre',E1,5))
    X=prep(N,O4+'w1.png',STATIC,'w1'); X,M=feet(X,chroma_mask(O4+'fig-w1.png',X,minsize=2000)); lay('w1',X,M,RH,'s1-05')
    Image.fromarray(np.clip(np.concatenate(CHK,0),0,255).astype(np.uint8)).save(O4+'check-whole.jpg',quality=92)
