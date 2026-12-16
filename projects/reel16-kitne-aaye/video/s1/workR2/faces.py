"""Round 2 face states on the locked heads: registered, skin-matched, only the features pasted. Run from projects/reel16-kitne-aaye.
faces.py  -> writes video/s1/workR2/layers.pkl {state: {box,img,m}} and the check sheets"""
import cv2,numpy as np,sys,pickle,os
sys.path.insert(0,'video/s1/workR2'); from jobs1 import B
W='video/s1/workR2/'; rd=lambda p:cv2.imread(p).astype(np.float32); K=lambda n:cv2.getStructuringElement(2,(n,n))
def reg(name,key,ell,thr=15,grow=7,feather=1.1,srcs=None):
    """ell in crop units 0..1254 (cx,cy,rx,ry,angle): where change is allowed; inside it only what really changed is used"""
    f,(x,y,X,Y)=B[key]; n=X-x; bs=(srcs if srcs is not None else rd(f))[y:Y,x:X]; st=cv2.resize(rd(W+f'out/{name}.png'),(n,n),interpolation=cv2.INTER_AREA); k=n/1254
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); al=np.zeros((n,n),np.float32)
    for cx,cy,rx,ry,an in ell:
        t=np.deg2rad(an); u=(xx-cx*k)*np.cos(t)+(yy-cy*k)*np.sin(t); v=-(xx-cx*k)*np.sin(t)+(yy-cy*k)*np.cos(t); al=np.maximum(al,((np.abs(u/(rx*k))**2.6+np.abs(v/(ry*k))**2.6)<1).astype(np.float32))
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6),(0,0),.8); keep=(cv2.dilate(al,K(5))==0).astype(np.uint8)
    cc,M=cv2.findTransformECC(g(bs),g(st),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),keep,5); st=cv2.warpAffine(st,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    skin=lambda i:(i[...,2]>185)&(i[...,2]-i[...,0]>70)&(i[...,1]>95); ring=(cv2.dilate(al,K(9))>0)&(al==0)&skin(bs)&skin(st); off=np.median(bs[ring]-st[ring],0); st=st+off*cv2.GaussianBlur(skin(st).astype(np.float32),(0,0),.8)[:,:,None]
    d=np.abs(st-bs).max(2); c=((cv2.GaussianBlur(d,(0,0),.8)>thr)&(al>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(2)); m=cv2.dilate(cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(9)),K(grow)).astype(np.float32)*al
    dk=((bs.max(2)<75)&(st.max(2)<75)).astype(np.uint8); m*=1-cv2.erode(dk,K(3)); m=cv2.GaussianBlur(m,(0,0),feather)
    print(f'{name} ecc {cc:.4f} shift {M[:,2].round(2)} scale {M[0,0]:.4f} skin {off.round(1)} rest p95 {np.percentile(d[keep>0],95):.1f} edge max {d[(cv2.dilate(al,K(5))>0)&(al==0)].max():.0f}'); return dict(box=(x,y,X,Y),img=st,m=m)
def put(im,*ds):
    o=im.copy()
    for d in ds: x,y,X,Y=d['box']; m=d['m'][:,:,None]; o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+d['img']*m
    return o
# allowed areas per head
E03=[(400,490,290,235,-4),(820,490,200,235,6)]; M03=[(590,900,240,150,-4)]
E04=[(215,500,130,150,0),(590,500,250,130,8)]; BR04=[(215,320,170,130,0),(590,370,260,150,12)]; M04=[(360,850,270,190,4)]
E05=[(255,510,130,130,0),(540,525,180,130,6)]; BR05=[(270,420,150,80,0),(560,430,190,110,12)]; M05=[(358,765,162,150,0)]
E07=[(230,650,180,190,0),(670,690,290,200,5)]; BR07=[(230,490,170,90,0),(650,500,330,170,12)]; M07=[(480,1010,200,110,0)]
def states(only=None):
    L={}; has=lambda n:os.path.exists(W+f'out/{n}.png')
    L['03_mouth']=reg('03-SM','03',M03); L['03_eyes_up']=reg('03-EU','03',E03)
    L['04_F1']=reg('04-F1','04',E04+BR04+M04); L['05_F1']=reg('05-F1','05',E05+BR05+M05); L['07_L']=reg('07-L','07',E07+BR07+M07)
    if has('04-F2'): L['04_F2']=reg('04-F2','04',E04+BR04+M04)
    if has('05-E0'): L['05_E0']=reg('05-E0','05',E05+BR05+M05)
    if has('07-L2'): L['07_L2']=reg('07-L2','07',E07+BR07+M07)
    return L
if __name__=='__main__':
    L=states(); pickle.dump(L,open(W+'layers.pkl','wb')); F=lambda n:rd(f'board/frames/{n}.png'); S='/private/tmp/claude-501/s/891374620254/scratchpad/'
    c=lambda i,k:cv2.resize(i[B[k][1][1]:B[k][1][3],B[k][1][0]:B[k][1][2]],(620,620),interpolation=cv2.INTER_CUBIC)
    t=[c(F('S1-03'),'03'),c(put(F('S1-03'),L['03_mouth']),'03'),c(put(F('S1-03'),L['03_mouth'],L['03_eyes_up']),'03'),c(put(F('S1-04'),L['04_F1']),'04'),c(put(F('S1-05'),L['05_F1']),'05'),c(put(F('S1-07'),L['07_L']),'07')]
    for n,s,k in (('04_F2','S1-04','04'),('05_E0','S1-05','05'),('07_L2','S1-07','07')):
        if n in L: t.append(c(put(F(s),L[n]),k))
    cv2.imwrite(S+'faces.png',np.vstack([np.hstack(t[i:i+3]) for i in range(0,len(t),3)]).clip(0,255))
