"""lib.py: everything at 2x of the master (1882x3344). patch() puts a crop edit back: registered on what must not change, tint matched on the ring, only inside one polygon."""
import sys, numpy as np, cv2; sys.path.insert(0,'../work-s2v5'); import comp as C
Z=2; W,H=941*Z,1672*Z
CROP={'bat':(250,790,460),'papa':(210,350,240),'mum':(620,350,190)}
def patch(base,f,crop,poly,fe=6,tint=True,al=True,verbose=True):
    x,y,s=[v*Z for v in (CROP[crop] if isinstance(crop,str) else crop)]; big=cv2.resize(base[y:y+s,x:x+s],(1254,1254),interpolation=cv2.INTER_CUBIC); e=C.load(f)
    pz=np.zeros((1254,1254),np.float32); [cv2.fillPoly(pz,[np.int32(p)],1) for p in poly]; bx=[]
    for p in poly: a,b,w,h=cv2.boundingRect(np.int32(p)); bx.append((a/1254,b/1254,(a+w)/1254,(b+h)/1254))
    wp=None
    if al: e,wp=C.align(big,e,bx)
    ring=cv2.dilate(pz,np.ones((31,31)))-pz
    if tint: e=e+np.median((big-e)[ring>0],0)
    m=cv2.GaussianBlur(cv2.erode(pz,np.ones((fe,fe))),(0,0),fe/2)*pz; m=cv2.resize(m,(s,s),interpolation=cv2.INTER_AREA)[...,None]; r=base.copy(); r[y:y+s,x:x+s]=base[y:y+s,x:x+s]*(1-m)+cv2.resize(e,(s,s),interpolation=cv2.INTER_AREA)*m
    if verbose: print(f,'' if wp is None else 'shift %.1f %.1f scale %.4f'%(wp[0,2],wp[1,2],wp[0,0]),'ring diff median %.1f 95%% %.0f'%tuple(np.percentile(np.abs(big-e).max(2)[ring>0],[50,95])))
    return r
def film(a): x,y=round((941-941/1.1)/2*Z),round((1672-1672/1.1)/2*Z); return cv2.resize(a[y:H-y,x:W-x],(W,H),interpolation=cv2.INTER_LANCZOS4).clip(0,255)
