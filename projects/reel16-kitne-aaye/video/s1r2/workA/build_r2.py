"""Reel 16 scene 1 round 2, shots 00 to 03, silent near-lossless 1080x1920, FILM frame numbers. Run from video/s1r2/workA: build_r2.py 00|01|02|03 [still f f f ...]
Files: 8 extra frames at both ends (00 starts at 120, right after the untouched hook). Hook functions and layers are read, never written."""
import cv2,numpy as np,pickle,subprocess,sys,os
from breath import build,breathe
OW,OH,FPS=1080,1920,30; R='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; S='/private/tmp/claude-501/s/438157822115/scratchpad/'
CORE={'00':(120,198),'01':(198,246),'02':(246,318),'03':(318,465)}; CAM={'00':(1.05,1.09,585,560),'01':(1.,1.03,480,610),'02':(1.,1.04,680,560),'03':(1.,1.07,430,600)}
sh=sys.argv[1]; C0,C1=CORE[sh]; F0,F1=C0-(0 if sh=='00' else 8),C1+8
ease=lambda t:(lambda t:t*t*(3-2*t))(min(1.,max(0.,t)))
def put(im,d,k=1.): x,y,X,Y=d['box']; m=d['m'][:,:,None]*k; im[y:Y,x:X]=im[y:Y,x:X]*(1-m)+d['img']*m
ls=lambda s:[s] if isinstance(s,str) else (s or [])
def dis(im,pts,f,n=0):
    """held drawing at f; n>0 (or a third value): soft change over n frames. None = the base still"""
    i=[k for k,q in enumerate(pts) if q[0]<=f][-1]; a,s=pts[i][:2]; n=pts[i][2] if len(pts[i])>2 else n
    if n and i and f<a+n:
        old=im.copy(); new=im.copy()
        for q in ls(pts[i-1][1]): put(old,L[q])
        for q in ls(s): put(new,L[q])
        t=(f-a+1)/(n+1); im[:]=old*(1-t)+new*t; return
    for q in ls(s): put(im,L[q])
def steam(im,cx,cy,w,h,f,seed,g=.34):
    """two soft drawn wisps rising from a cup: cx,cy = middle of the rim"""
    H,W=im.shape[:2]; y0=max(0,int(cy-h)); x0,x1=max(0,int(cx-w*1.2)),min(W,int(cx+w*1.2)); yy,xx=np.mgrid[y0:int(cy),x0:x1].astype(np.float32); u=(cy-yy)/h; t=f/FPS; l=np.zeros_like(u)
    for k in range(2):
        ph=seed*1.7+k*2.6; c=cx+(k-.5)*w*.42+w*.22*np.sin(u*5.2-t*2.0+ph)*(.35+u)+w*.08*np.sin(u*11-t*3.2+ph*2); s=w*(.045+.10*u); v=.62+.38*np.sin(u*7.5-t*2.7+ph*1.3); l+=np.exp(-((xx-c)**2)/(2*s*s))*v*(.75 if k else 1)
    l=np.clip(l*g*np.clip(u/.10,0,1)*np.clip((1-u)/.65,0,1)**1.3,0,.6)[:,:,None]; im[y0:int(cy),x0:x1]=im[y0:int(cy),x0:x1]*(1-l)+np.array([226,240,250],np.float32)*l
def camera(im,s,fx,fy):
    H,Wd=im.shape[:2]; b=max(OW/Wd,OH/H)*1.0005; ox,oy=(OW-Wd*b)/2,(OH-H*b)/2; k=b*s; px,py=fx*b+ox,fy*b+oy
    M2=np.float32([[k,0,px-fx*k],[0,k,py-fy*k]])*2; M2[:,2]+=.5; big=cv2.warpAffine(im,M2,(OW*2,OH*2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o=cv2.resize(big,(OW,OH),interpolation=cv2.INTER_AREA)
    return o+(o-cv2.GaussianBlur(o,(0,0),1.1))*.35
curve=lambda pts,f:(lambda i:pts[i][1]+(pts[i+1][1]-pts[i][1])*ease((f-pts[i][0])/(pts[i+1][0]-pts[i][0])))(max(0,min(len(pts)-2,[k for k,q in enumerate(pts) if q[0]<=f][-1])))
if sh!='00': L=pickle.load(open(f'L{sh}r.pkl' if sh in('02','03') else R+f'video/s1/workA/L{sh}.pkl','rb'))
# ---- 00: the hook's last picture becomes the same table 100 days earlier
if sh=='00':
    cwd=os.getcwd(); os.chdir(R); sys.path[:0]=['video/hook/work','board/preview']; a_=sys.argv; import build_hook as HK, build_s1 as PV; from PIL import Image,ImageDraw,ImageFont
    HK.on[120:124]=np.array([.5,.3,.16,.06])*HK.on[119]; EV=cv2.imread('video/s1/workR2/final/S1-00.png').astype(np.float32); LS=cv2.imread('board/refs/s100-sheet.png',-1).astype(np.float32); os.chdir(cwd)
    def mark(i,Q,box):
        k=3; u0,v0,u1,v1=box; q=[PV.lerp(Q,u0,v0),PV.lerp(Q,u1,v0),PV.lerp(Q,u1,v1),PV.lerp(Q,u0,v1)]; l=PV.warp(PV.mark(),[(x*k,y*k) for x,y in q],(941*k,1672*k)); l=cv2.resize(np.asarray(l),(941,1672),interpolation=cv2.INTER_AREA).astype(np.float32)/255; return i*(1-l[:,:,None]*(1-np.array([38,30,214],np.float32)/255))
    SHEET=mark(LS[...,:3],[(232,905),(782,905),(868,1494),(149,1496)],(.44,.03,.98,.455)); SA=LS[...,3]/255; m=(SA>.5).astype(np.float32); SH=cv2.GaussianBlur(np.roll(np.roll(m,6,0),4,1),(0,0),6)*.38
    t=Image.new('L',(941*2,1672*2)); ImageDraw.Draw(t).text((941,2006),'100 din pehle',font=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',160,index=2),fill=255,anchor='mm'); TXT=(cv2.resize(np.asarray(t),(941,1672),interpolation=cv2.INTER_AREA).astype(np.float32)/255)[:,:,None]
SL={178:-660,179:-430,180:-250,181:-128,182:-54,183:-17,184:-5}
def f00(f):
    im=EV.copy(); k=ease((f-129)/8)   # only when the phone has gone from the wood
    if k: im=im*(1-TXT*k)+255*TXT*k
    if f>=178:
        dx=SL.get(f,0); v=abs(dx-SL.get(f+1,0))*.35; M=np.float32([[1,0,dx],[0,1,-dx*.03]]); n=int(v)//2*2+1; w=lambda a:(lambda q:cv2.blur(q,(n,1)) if n>2 else q)(cv2.warpAffine(a,M,(941,1672),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT))
        s=w(SH)[:,:,None]; a=w(SA)[:,:,None]; im=im*(1-s); im=im*(1-a)+w(SHEET*SA[:,:,None])
    steam(im,140,338,105,250,f,2,.36)
    if f<144:
        h=HK.phone(HK.dust(HK.P2.copy(),f),'H2',f,4.2,.4,(9.,-10.),58); t=np.full((1672,1,1),ease((f-119)/25),np.float32); t[862:]=ease((f-119)/15); im=h*(1-t)+im*t
    return im
# ---- 01: "...aaye!", then he keeps the grin and waits for Papa, still out of breath
M01=[(0,'b1_M1'),(196,'b1_M3'),(200,'b1_M1'),(202,'b1_M3'),(204,'b1_M1'),(206,'b1_M4'),(209,None),(216,'b1_M1'),(219,'b1_M3')]
E01=[(0,None),(228,'b1_EC'),(231,None)]; P01=[(0,None),(239,'p1_JOY',3)]
BR1=[(0,0),(198,.5),(207,3.4),(218,0),(228,3.0),(239,.2),(250,2.3),(262,.4),(300,0)]
def f01(f):
    im=breathe(L['base'],BR,curve(BR1,f)); dis(im,E01,f); dis(im,M01,f); dis(im,P01,f); steam(im,803,514,58,135,f,1); return im
# ---- 02: "Arre waah! Aur baaki eighteen..."
M02=[(0,'p2_0'),(255,'p2_M1'),(256,'p2_M2'),(259,'p2_M1'),(261,'p2_0'),(262,'p2_M2'),(266,'p2_M1'),(268,'p2_0'),(271,'p2_M4'),(273,'p2_M2'),(277,None),(279,'p2_0'),(282,'p2_M2'),(285,'p2_M1'),(289,None),(293,'p2_M1'),(297,None),(300,'p2_M1'),(306,'p2_0'),(311,'p2_M1'),(312,None),(316,'p2_0'),(318,'p2_M2'),(322,'p2_M1')]
E02=[(0,['p2_BP']),(279,['p2_BJ','p2_EC']),(282,['p2_BJ'])]; MU2=[(0,'m2_0'),(304,None,4)]
def f02(f):
    im=L['base'].copy(); dis(im,E02,f); dis(im,M02,f); dis(im,MU2,f); steam(im,489,640,38,105,f,2); steam(im,693,754,46,120,f,3); return im
# ---- 03: the fall
# line drawings change on a frame, never through a ghost; the in-betweens are drawn (IB, EM, and sm on the way to the bigger smile)
B3=[(0,['b3_A']),(343,['IB','A_mo']),(346,['B_ey','A_mo']),(361,['b3_H2','A_mo']),(363,['b3_H2','B_mo']),(364,['b3_H2']),(366,None),(425,['EM0']),(427,['sm','EM0']),(429,['sm','up']),(431,['D2mo','up']),(448,['b3_H2','D2mo']),(450,['b3_H2','sm']),(451,['sm'])]
PA3=[(0,'pa_T1'),(316,'pa_T2'),(318,'pa_L2m'),(323,'pa_T1'),(324,None),(328,'pa_T1'),(331,'pa_L2m'),(336,'pa_T1'),(340,'pa_T2'),(343,'pa_T1'),(345,None),(354,'pa_L2',2),(363,None,2),(372,'pa_L2',3),(384,'pa_T1',3),(392,'pa_T2',4)]
MU3=[(0,'mu_T1'),(333,'mu_T2',3),(345,'mu_L2'),(349,None),(359,'mu_L2',2),(368,None,2),(377,'mu_L2',3),(387,'mu_T2',3),(397,'mu_T1',4)]
HA3=[(0,None),(390,'H1'),(396,'H2'),(402,'H3')]
BR3=[(0,2.2),(338,2.2),(350,4.2),(362,4.2),(398,0),(424,0),(433,4.6),(437,4.6),(452,.5),(500,.5)]
def f03(f):
    im=breathe(L['base'],BR,curve(BR3,f)); dis(im,PA3,f); dis(im,MU3,f); dis(im,B3,f); dis(im,HA3,f); steam(im,844,492,52,125,f,4,.32); steam(im,557,727,42,95,f,5,.30); return im
BR=(L['breath'] if sh=='03' else build(L['base'].astype(np.float32),'01')) if sh in('01','03') else None
DRAW=dict(zip(CORE,(f00,f01,f02,f03)))[sh]
def push(f):
    a,b,x,y=CAM[sh]
    if sh=='00': u=f-119.; r=14.; N=C1-119-r/2; q=u*u/(2*r) if u<r else u-r/2; return a+(b-a)*q/N,x,y   # the hook's push has just come to rest: start again without a jerk
    return a+(b-a)*max(0,f-F0)/(F1-1-F0),x,y
frame=lambda f:np.clip(camera(DRAW(f).astype(np.float32),*push(f)),0,255).round().astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>2:
        t=[]
        for f in map(int,sys.argv[3:]): q=cv2.resize(frame(f),(405,720),interpolation=cv2.INTER_AREA); cv2.putText(q,str(f),(8,28),0,.8,(0,0,0),4); cv2.putText(q,str(f),(8,28),0,.8,(255,255,255),2); t.append(q)
        while len(t)%6: t.append(t[0]*0)
        cv2.imwrite(S+f'st{sh}.png',np.vstack([np.hstack(t[i:i+6]) for i in range(0,len(t),6)])); sys.exit()
    out=f'../shots/S1-{sh}.mp4'; tmp=f'tmp-{sh}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','6','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
    for f in range(F0,F1): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,out); print(out,F1-F0)
