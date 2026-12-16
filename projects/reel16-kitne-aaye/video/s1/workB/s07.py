import sys; from common import *; from feats import patch,put
import pickle
def build():
    d=np.load(W+'boy2.npz'); near=d['c'].astype(np.float32); a=d['a'].astype(np.float32)/255
    M=[(702,1194,42,21,0)]; L={}
    for n in ('M1','M2','M3','M4'): L[n]=patch('07-'+n,'07f',[(704,1199,41,26,4)])
    L['MW']=patch('07-MW','07f',[(704,1199,41,26,4)])
    L['BW']=patch('07-MW','07f',[(758,1064,58,25,14)],1.0)
    for n in ('EC','EH'): L[n]=patch('07-'+n,'07f',[(757,1112,56,24,0),(655,1101,29,26,10)],1.0)
    far=rd('board/refs/s107-far.png'); soft=rd('board/refs/s107-far-soft.png'); e=[(np.abs(cv2.GaussianBlur(far,(0,0),s)-soft)[200:1300,50:560].mean(),s) for s in np.arange(.6,4,.2)]; sg=min(e)[1]; print('far blur',min(e))
    B=__import__('mkjobs1').B['07h'][1]; x,y,X,Y=B; hb=far.copy(); st_=cv2.resize(rd(W+'out/07-hand.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA)
    g=lambda q:cv2.cvtColor(q.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY); mk=np.ones((Y-y,X-x),np.uint8); cv2.fillPoly(mk,[np.array([[45,15],[130,15],[240,180],[240,240],[70,240]])],0)
    cc,T=cv2.findTransformECC(g(far[y:Y,x:X]),g(st_),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-6),mk,5); print('hand ecc',cc,T[:,2]); st_=cv2.warpAffine(st_,T,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    h=np.zeros((Y-y,X-x),np.uint8); cv2.fillPoly(h,[np.array([[40,14],[135,14],[160,70],[190,140],[208,178],[178,214],[160,232],[150,232],[40,125]])],255); h=cv2.GaussianBlur(h,(0,0),2).astype(np.float32)[:,:,None]/255
    hb[y:Y,x:X]=hb[y:Y,x:X]*(1-h)+st_*h; L['hand']=soft+cv2.GaussianBlur(hb-far,(0,0),sg); cv2.imwrite(W+'in/07-handcheck.png',cv2.resize(np.hstack([far[y:Y,x:X],hb[y:Y,x:X]]),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).clip(0,255))
    L.update(near=near,a=a,soft=soft); return L
L=build()
#            Pa-      p   aa        a       (blink)    ki      s     i     k    o          d     e        n     a         m       a        t
MOUTH=[(0,0),(394,'M1'),(395,'M2'),(398,'M1'),(399,0),(402,'M2'),(409,'M1'),(411,0),(420,'M3'),(426,'M1'),(427,'M4'),(430,'M1'),(432,'M3'),(436,'M1'),(437,'M2'),(440,0),(442,'M2'),(445,'M1'),(448,'M3'),(450,'M1'),(452,'MW')]
EYES=[(0,0),(412,'EH'),(413,'EC'),(416,'EH'),(418,0),(457,'EH'),(458,'EC'),(461,'EH'),(463,0)]
HAND=[(0,0),(461,1),(465,0),(469,1),(473,0)]
def fn(f):
    im=L['near'].copy(); m=st(MOUTH,f); e=st(EYES,f); bw=float(f>=458)
    if bw>0: put(im,L['BW'],float(bw))
    if m: put(im,L[m])
    if e: put(im,L[e])
    s=1+.05*ease((f-384)/108.*.86+.07)-.05*ease(.07); br=-2.6*np.sin(np.pi*np.clip((f-396)/78.,0,1))**2; far=cam(L['hand'] if st(HAND,f) else L['soft'],*ROOM(f))
    A=np.dstack([im*L['a'][:,:,None],L['a']]); n=cam(A,s,770,1120,0,7+br,cv2.BORDER_REPLICATE); al=np.clip(n[:,:,3:],0,1); return sharp(far*(1-al)+n[:,:,:3])
if __name__=='__main__':
    if sys.argv[1]=='strip': strip(fn,[int(x) for x in sys.argv[3].split(',')],sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 640,eval(sys.argv[5]) if len(sys.argv)>5 else None)
    else: os.makedirs('video/s1/shots',exist_ok=True); write('video/s1/shots/S1-07.mp4',384,492,fn)
