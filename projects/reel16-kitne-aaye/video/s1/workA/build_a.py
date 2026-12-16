"""Reel 16 S1-01..03, silent near-lossless shots, scene frame numbers. Run from video/s1/workA: build_a.py 01|02|03 [still f f f ...]
Files hold 6 extra frames at both ends where they exist: 01 = f0..55, 02 = f44..126, 03 = f115..203."""
import cv2,numpy as np,pickle,subprocess,sys,os
OW,OH,FPS=1080,1920,30; RANGE={'01':(0,56),'02':(44,127),'03':(115,204)}; CAM={'01':(1.04,480,610),'02':(1.04,680,560),'03':(1.05,430,580)}
sh=sys.argv[1]; L=pickle.load(open(f'L{sh}.pkl','rb')); F0,F1=RANGE[sh]
def at(pts,f): return [s for a,s in pts if a<=f][-1]
def put(im,d,k=1.):
    x,y,X,Y=d['box']; m=d['m'][:,:,None]*k; im[y:Y,x:X]=im[y:Y,x:X]*(1-m)+d['img']*m
def dis(im,pts,f,n=0):
    """held drawing at f; n>0: dissolve of n frames into each new one. State None = the base still"""
    i=[k for k,q in enumerate(pts) if q[0]<=f][-1]; a,s=pts[i][:2]; n_=pts[i][2] if len(pts[i])>2 else n
    if n_ and i and f<a+n_:
        old=im.copy(); p=pts[i-1][1]
        for q in ([p] if isinstance(p,str) else p or []): put(old,L[q])
        new=im.copy()
        for q in ([s] if isinstance(s,str) else s or []): put(new,L[q])
        t=(f-a+1)/(n_+1); im[:]=old*(1-t)+new*t; return
    for q in ([s] if isinstance(s,str) else s or []): put(im,L[q])
def steam(im,cx,cy,w,h,f,seed,g=.30):
    """two soft drawn wisps rising from a cup: cx,cy = middle of the rim"""
    H,W=im.shape[:2]; y0=max(0,int(cy-h)); x0,x1=max(0,int(cx-w*1.2)),min(W,int(cx+w*1.2)); yy,xx=np.mgrid[y0:int(cy),x0:x1].astype(np.float32); u=(cy-yy)/h; t=f/FPS; l=np.zeros_like(u)
    for k in range(2):
        ph=seed*1.7+k*2.6; c=cx+(k-.5)*w*.42+w*.22*np.sin(u*5.2-t*2.3+ph)*(.35+u)+w*.08*np.sin(u*11-t*3.7+ph*2); s=w*(.045+.10*u); v=.62+.38*np.sin(u*7.5-t*3.1+ph*1.3)
        l+=np.exp(-((xx-c)**2)/(2*s*s))*v*(.75 if k else 1)
    l=np.clip(l*g*np.clip(u/.10,0,1)*np.clip((1-u)/.65,0,1)**1.3,0,.6)[:,:,None]; im[y0:int(cy),x0:x1]=im[y0:int(cy),x0:x1]*(1-l)+np.array([226,240,250],np.float32)*l
def camera(im,s,fx,fy):
    H,Wd=im.shape[:2]; b=max(OW/Wd,OH/H)*1.0005; ox,oy=(OW-Wd*b)/2,(OH-H*b)/2; k=b*s; px,py=fx*b+ox,fy*b+oy
    M2=np.float32([[k,0,px-fx*k],[0,k,py-fy*k]])*2; M2[:,2]+=.5; big=cv2.warpAffine(im,M2,(OW*2,OH*2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=cv2.resize(big,(OW,OH),interpolation=cv2.INTER_AREA)
    return o+(o-cv2.GaussianBlur(o,(0,0),1.1))*.35
# ---- 01: mouths on the measured levels of "Papa! Eighty-two aaye!"
M01=[(0,'b1_0'),(3,None),(7,'b1_0'),(9,None),(13,'b1_M1'),(24,'b1_M3'),(28,'b1_M1'),(29,'b1_M3'),(32,'b1_M1'),(33,'b1_M4'),(37,None),(42,'b1_M3')]
E01=[(0,None),(18,'b1_EC'),(21,None)]
P01=[(0,None),(11,'p1_EC'),(14,None)]+([(37,'p1_JOY')] if 'p1_JOY' in L else [])
def f01(f):
    k=[1,.52,.2,.05,0][min(f,4)]
    im=L['base'].copy()
    if k:
        d=np.float32([[1,0,-17*k],[0,1,10*k]]); w=lambda a:cv2.warpAffine(a,d,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        p=np.clip(w(L['paper']),0,1)[:,:,None]; pz=np.clip(L['paper']*1.5,0,1)[:,:,None]; o=im*(1-pz)+L['wood']*pz; o=o*(1-p)+w(L['sheet'])*p; h=L['hand'][:,:,None]; im=o*L['sha']*(1-h)+im*h
    dis(im,E01,f); dis(im,M01,f); dis(im,P01,f); steam(im,803,514,58,125,f,1); return im
# ---- 02: "Arre waah! Aur baaki eighteen"
M02=[(0,'p2_0'),(58,'p2_M1'),(59,'p2_M2'),(62,None),(68,'p2_M1'),(69,'p2_M4'),(74,'p2_M2'),(82,'p2_M1'),(84,'p2_M4'),(89,'p2_0'),(91,'p2_M2'),(96,'p2_M1'),(98,None),(104,'p2_M1'),(109,'p2_0'),(112,'p2_M1'),(113,None),(119,'p2_M1')]
E02=[(0,['p2_BP']),(82,['p2_BJ','p2_EC']),(85,['p2_BJ'])]
MU2=[(0,'m2_0'),(106,None)]; ME2=[(0,None),(69,'m2_EC'),(72,None)]; SE2=[(0,None),(94,'s2_EC'),(97,None)]; BE2=[(0,None),(60,'b2_EC'),(63,None)]
def f02(f):
    im=L['base'].copy(); dis(im,E02,f); dis(im,M02,f); dis(im,MU2,f); dis(im,ME2,f); dis(im,SE2,f)
    if 'b2_EC' in L: dis(im,BE2,f)
    steam(im,489,640,38,95,f,2); steam(im,693,754,46,110,f,3); return im
# ---- 03: "kahan gaye?", the laugh, the hurt, his own late laugh
B3=[(0,'b3_A'),(138,['b3_H2','A_mo']),(140,['B_ey','A_mo']),(145,['B_ey','B_mo']),(152,'b3_H'),(154,None),(178,'b3_H2'),(180,'b3_D2'),(181,'b3_D'),(185,'b3_D3'),(187,'b3_D'),(190,'b3_D3'),(193,'b3_D2')]
PA3=[(0,'pa_T1'),(126,'pa_L2m'),(132,'pa_T1'),(138,'pa_T2'),(147,None),(151,'pa_L2'),(152,None),(155,'pa_L2'),(157,None),(162,'pa_L2'),(172,None),(184,'pa_L2')]
MU3=[(0,'mu_T1'),(136,'mu_T2'),(148,'mu_L2'),(150,None),(160,'mu_L2'),(168,None),(180,'mu_L2'),(194,'mu_T2')]
def f03(f):
    im=L['base'].copy(); dis(im,PA3,f); dis(im,MU3,f); dis(im,B3,f); steam(im,844,492,52,115,f,4,.26); steam(im,557,727,42,90,f,5,.24); return im
DRAW={'01':f01,'02':f02,'03':f03}[sh]
def frame(f): s,x,y=CAM[sh]; return np.clip(camera(DRAW(f),1+(s-1)*(f-F0)/(F1-1-F0),x,y),0,255).round().astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>2:
        S='/private/tmp/claude-501/s/475202814710/scratchpad/'; fs=list(map(int,sys.argv[2:])); t=[cv2.resize(frame(f),(360,640),interpolation=cv2.INTER_AREA) for f in fs]; cv2.imwrite(S+f'st{sh}.png',np.hstack(t)); sys.exit()
    out=f'../shots/S1-{sh}.mp4'; tmp=f'tmp-{sh}.mp4'; os.makedirs('../shots',exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','6','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
    for f in range(F0,F1): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,out); print(out,F1-F0)
