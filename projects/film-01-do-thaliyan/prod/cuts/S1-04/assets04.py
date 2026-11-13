"""S1-04 (P2), fix round 1. Plate = P2-N. Every matte is the HANDS' OUTLINE only: the model's arms-only cut-out pass
(chroma/<k>.png, arms on flat magenta) is the alpha, the drawing gives the colours. Hand shadows are multiply maps over the
master, so the mat's rope edge is always the master's. K1, A, B, C also carry the whole thali through ONE fixed ellipse (the
food is turning). After the turn the lower hand is ONE drawn layer (L0's lower hand) that slides out to the right edge;
L0, L1, L2 give the upper hand only."""
import sys, os; sys.path.insert(0,'prod/cuts/G1'); from g1lib import *
D='prod/cuts/S1-04/'; A='video/s1-prod/s1-04/assets/'; os.makedirs(D+'work',exist_ok=True)
N=load('prod/masters/P2-N.png'); STATIC=[(0,0,560,420),(1100,60,1650,470),(250,770,660,890),(590,0,680,480)]
PLATE=shape('e',(676,586,1246,834),4); AB=(640,430,1672,941); CHK={}
for f in os.listdir(A):
    if f.startswith('h-') or f.startswith('s-'): os.remove(A+f)
def out(name,X,M,S):
    save_rgba1x_up(mix(N*S[...,None],X,M),M,AB,D+'work/'+name,A+'h-%s.png'%name); save_shadow(S,AB,A+'s-%s.png'%name); CHK[name]=(mix(N*S[...,None],X,M),M)
def split(M):
    lab,k=ndi.label(M>0.5); sz=ndi.sum(M>0.5,lab,range(1,k+1)); idx=list(1+np.argsort(-sz)[:2]); cy=[ndi.center_of_mass(lab==i)[0] for i in idx]
    up,lo=(idx[0],idx[1]) if cy[0]<cy[1] else (idx[1],idx[0])
    yb=(np.where(lab==up)[0].max()+np.where(lab==lo)[0].min())/2
    g=lambda i: np.clip(ndi.gaussian_filter(ndi.binary_dilation(lab==i,iterations=2).astype(np.float32),1.0),0,1)*M
    return g(up),g(lo),yb
yy=np.mgrid[0:H,0:W][0]
for k in ['K1','A','B','C','K2','L0','L1','L2']:
    X=prep(N,D+k+'.png',STATIC,k); M=chroma_mask(D+'chroma/%s.png'%k,X)
    if k in ('K1','A','B','C'):
        Mp=np.maximum(M,PLATE); S=shadowmap(X,N,Mp,reach=90); out(k,X,Mp,S)
    else:
        S=shadowmap(X,N,M,reach=90)
        if k=='K2': out(k,X,M,S)
        elif k=='L2': out('L2u',X,M,S)
        else:
            up,lo,yb=split(M); w=np.clip((yy-yb+12)/24,0,1); out(k+'u',X,up,1-(1-S)*(1-w))
            if k=='L0': out('L0lo',X,lo,1-(1-S)*w); print('L0 lower hand bbox (1x)',bbox(lo,0),'split y',yb)
    d=dm(X,N)*(1-np.maximum(M,PLATE if k in 'K1ABC' else 0)); print(k,'hand px',int((M>.5).sum()))
json.dump({'AB':[2*v for v in AB]},open(D+'work/boxes.json','w'))
ks=list(CHK); x0,y0,x1,y1=(620,430,1672,941); w,h=(x1-x0)//2,(y1-y0)//2; cs=Image.new('RGB',(4*w,(len(ks)+1)//2*h))
for i,k in enumerate(ks):
    F,M=CHK[k]; mg=np.zeros_like(N); mg[...,0]=255; mg[...,2]=255
    cs.paste(Image.fromarray(np.clip(F,0,255).astype(np.uint8)).crop((x0,y0,x1,y1)).resize((w,h)),((i%2)*2*w,(i//2)*h)); cs.paste(Image.fromarray(mix(mg,F,M).astype(np.uint8)).crop((x0,y0,x1,y1)).resize((w,h)),((i%2)*2*w+w,(i//2)*h))
cs.save(D+'work/check-mattes.jpg',quality=88)
