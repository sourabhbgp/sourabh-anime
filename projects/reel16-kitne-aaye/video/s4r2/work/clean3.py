"""Scene 4-3, clean edges of the head move: her sleeve edge read off still 3h (seen rows kept, hidden rows run through smoothly), his cut-outs trimmed to the face outline."""
import cv2, numpy as np
from scipy.interpolate import UnivariateSpline
H,W=3344,1882; k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
G=np.float32([(1365,430),(1315,500),(1285,590),(1270,680),(1247,740),(1222,800),(1195,850),(1170,900),(1140,955),(1105,1010),(1075,1080),(1047,1150),(1010,1250),(982,1310)])
def edge(B):
    L=B.max(2).astype(int); ys=np.arange(440,1310); g=np.interp(ys,G[:,1],G[:,0]); c=[]
    for y,x in zip(ys,g):
        r=np.arange(int(x)-22,int(x)+23); q=r[L[y,r]<95]
        if 4<=len(q)<=14 and q[-1]-q[0]<=14 and L[y,q[0]-6]>150 and L[y,q[-1]+6]>150: c.append((y,q.mean(),len(q)))
    c=np.float32(c); s=UnivariateSpline(c[:,0],c[:,1],k=3,s=len(c)*2.); print('  sleeve edge seen in',len(c),'of',len(ys),'rows, misfit',round(float(np.abs(s(c[:,0])-c[:,1]).max()),1),'px, line',np.median(c[:,2]),'px wide'); return ys,s(ys),float(np.median(c[:,2]))
def face(I,seed):
    hs=cv2.cvtColor(I,40).astype(int); s=((hs[...,0]>=3)&(hs[...,0]<=17)&(hs[...,1]>75)&(hs[...,2]>150)).astype(np.uint8); s[:900]=0; s=cv2.morphologyEx(s,cv2.MORPH_OPEN,k(2)); n,l=cv2.connectedComponents(s,connectivity=4); return (l==l[seed[1],seed[0]]).astype(np.uint8)
def trimA(A,m):
    m=m.copy(); near=cv2.dilate(face(A,(1000,1200)),k(11))>0; z=np.zeros((H,W),bool); z[1090:1445,795:]=True; m[z&~near]=0; return m
def trimB(B,m,e):
    m=m.copy(); ys,x,w=e; near=cv2.dilate(face(B,(920,1200)),k(11))>0; z=np.zeros((H,W),bool); z[900:1330,900:]=True; m[z&near&(B.max(2)<110)]=255
    for y,c in zip(ys,x): m[y,int(round(c-w/2-1)):]=0
    m[422:440,1302:]=0; return m
def room(bg,B,mB,e):
    ys,x,w=e; o=bg.copy(); h=cv2.dilate(mB,k(6))>0; L=B.max(2); l,r=[],[]
    for y,c in zip(ys,x):
        c=int(c)
        if y>520: q=np.arange(c-40,c-9); q=q[(~h[y,q])&(L[y,q]>150)]; l.append(B[y,q])
        q=np.arange(c+9,c+40); r.append(B[y,q][L[y,q]>150])
    sofa,slv=np.median(np.vstack(l),0),np.median(np.vstack(r),0)
    for y,c in zip(ys,x):
        c=int(round(c)); a=o[y]; hh=h[y].copy()
        if y>=476: a[850:c][(np.abs(a[850:c].astype(int)-sofa).max(1)>18)]=sofa
        if y<1090: a[c:c+55][np.abs(a[c:c+55].astype(int)-slv).max(1)>14]=slv
        elif y<1290: a[c:c+7]=slv
    p=np.zeros((H,W),np.uint8); cv2.polylines(p,[np.round(np.c_[x,ys]*16).astype(np.int32)],False,255,6,cv2.LINE_AA,4); q=p[...,None]/255.; return (o*(1-q)+np.float32([4,6,10])*q).round().astype(np.uint8)
