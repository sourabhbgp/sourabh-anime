"""Drawing -> locked plate. Only the arm zone comes from the drawing; the bat of S1-04 is always the rigid cut-out, hands over it."""
import cv2,numpy as np,bat,os
rd=bat.rd; H,Wd=1672,941; ga=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s); EL=lambda n:cv2.getStructuringElement(2,(n,n))
def poly(*P):
    z=np.zeros((H,Wd),np.uint8)
    for p in P: cv2.fillPoly(z,[np.int32(p)],1)
    return z
def reg(path,plate,box,still,name=''):
    """drawing (square) onto the plate, registered on what must not move, colours matched there"""
    x,y,X,Y=box; b=plate[y:Y,x:X]; s=cv2.resize(rd(path),(X-x,Y-y),interpolation=cv2.INTER_AREA); g=lambda q:ga(cv2.cvtColor(q.clip(0,255).astype(np.uint8),6),.8); m=still[y:Y,x:X].astype(np.uint8)
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,400,1e-7),m,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    d=np.abs(s-b).max(2); k=(m>0)&(d<26); off=np.median((b-s)[k],0); print(name,'ecc %.4f'%cc,'shift',M[:,2].round(2),'colour',off.round(1),'still area p95 diff',np.percentile(d[m>0],95).round(1)); o=plate.copy(); o[y:Y,x:X]=s+off; return o
def zone(plate,s,z,f=2.5):
    m=ga(z,f)[:,:,None]; return plate*(1-m)+s*m
def skin(q):
    """hand with its ink: the skin colour, then the dark line round it"""
    b,g,r=[ga(q[...,i],.6) for i in range(3)]; k=((r-b>100)&(r>165)&(g-b<78)&(g-b>18)).astype(np.uint8); return k
INK=np.array([12,13,16.])
def overbat(im,B,H_,f=2.5):
    """rigid bat with one clean ink line over the picture; close to a hand (H_) the drawing itself stays, its wood and grip toned like the rigid bat"""
    c,m,_=B; s=np.clip((m-.55)/.4,0,1)[:,:,None]; c2=c*s+INK*(1-s); h=np.maximum(ga(cv2.dilate(m,EL(3)),.45),m)[:,:,None]; o=im*(1-h)+c2*h
    d=c-im; es=np.exp(-((im-np.array([86,153,246.]))**2).sum(2)/(2*20**2)); k=((np.abs(d).max(2)<45)&(m>.97)&(es<.25)).astype(np.float32); w=ga(k,9)[:,:,None]; low=ga(d*k[:,:,None],9)/(w+1e-3); ink=np.clip((im.max(2)-45)/40,0,1)
    r=im+low*np.clip(w*3,0,1)*(m*(1-np.clip(es*2.2,0,1))*ink)[:,:,None]; a=ga(H_,f)[:,:,None]; return o*(1-a)+r*a
def side(*I): return np.hstack(I).clip(0,255).astype(np.uint8)
S=lambda p,i:cv2.imwrite(p,np.asarray(i).clip(0,255).round().astype(np.uint8))
