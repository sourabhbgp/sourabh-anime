"""S3-3: one drawing (3-K-t1), three feature pastes on the locked head."""
import sys; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
K=load('3-K-t1.png'); D=load('../refs/s3/ld-dm-t1.png'); H,W=K.shape[:2]
def mouth(base,cx,cy,tx=571,ty=553,s=.86,w=62,h=44):
    M=np.float32([[s,0,tx-s*cx],[0,s,ty-s*cy]]); E=cv2.warpAffine(D,M,(W,H),flags=cv2.INTER_AREA)
    bx=(slice(ty-h//2-8,ty+h//2+14),slice(tx-w//2-8,tx+w//2+8)); sk=lambda a:np.median(a[bx][(a[bx].sum(2)>np.percentile(a[bx].sum(2),60))],0)
    E=np.clip(E*(sk(K)/sk(E)),0,255); m=np.zeros((H,W),np.float32); cv2.ellipse(m,(tx,ty+5),(w//2+4,h//2+4),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),2); return paste(base,E,m)
def gaze(base,eyes,Z=4):
    o=base.copy()
    for (cx,cy,rx,ry,dx,dy,poly) in eyes:
        x0,y0,x1,y1=int(cx-70),int(cy-45),int(cx+75),int(cy+45); z=cv2.resize(base[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); h,w=z.shape[:2]
        L=lambda P:[((x-x0)*Z,(y-y0)*Z) for x,y in P]
        win=np.zeros((h,w),np.uint8); cv2.fillPoly(win,[np.array(L(poly),np.int32)],1); win=(cv2.GaussianBlur(win.astype(np.float32),(0,0),Z*.4)>.5).astype(np.uint8)
        el=lambda g:cv2.ellipse(np.zeros((h,w),np.uint8),(int((cx-x0)*Z),int((cy-y0)*Z)),(int((rx+g)*Z),int((ry+g)*Z)),0,0,360,1,-1)
        big=el(4)&win; ir=el(0.6)&win; lum=z.mean(2)
        white=np.median(z[(win>0)&(big==0)&(lum>165)],0); sh=np.median(z[(win>0)&(big==0)&(lum>120)&(lum<=165)],0) if ((win>0)&(big==0)&(lum>120)&(lum<=165)).sum()>50 else white*.85
        d=cv2.distanceTransform(np.vstack([np.zeros((1,w),np.uint8),win]),cv2.DIST_L2,3)[1:]
        top=np.argmax(win,0); yy=np.arange(h)[:,None]-top[None]; fill=np.where((yy<5*Z)[...,None],sh,white)      # the lid's shade, then white
        f=cv2.GaussianBlur(big.astype(np.float32),(0,0),1.2)[...,None]; t=z*(1-f)+fill*f
        M=np.float32([[1,0,dx*Z],[0,1,dy*Z]]); E=cv2.warpAffine(z,M,(w,h)); mm=cv2.warpAffine(ir,M,(w,h),flags=cv2.INTER_NEAREST)&win
        # where the iris was cut by the lid, its moved top is filled with its own dark ring
        ell=cv2.warpAffine(cv2.ellipse(np.zeros((h,w),np.uint8),(int((cx-x0)*Z),int((cy-y0)*Z)),(int(rx*Z),int(ry*Z)),0,0,360,1,-1),M,(w,h),flags=cv2.INTER_NEAREST)&win&(1-mm)
        t[ell>0]=(38,26,26); g=cv2.GaussianBlur(mm.astype(np.float32),(0,0),1.2)[...,None]; t=t*(1-g)+E*g
        o[y0:y1,x0:x1]=cv2.resize(t.astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    return o
save(K,'out/3-open.png')
A=mouth(K,545,697); save(A,'out/3-lips-meet.png'); save(mouth(K,1378,697,s=.72),'out/3-part-small.png')
q=lambda P:[(x/5+380,y/5+380) for x,y in P]
G=[(442,441,21,23,8,0,q([(105,342),(160,300),(212,264),(255,238),(300,215),(350,201),(440,193),(510,203),(555,247),(565,300),(545,375),(400,428),(270,448),(165,410)])),
   (600,418,19,21,7,0,q([(1004,200),(1014,155),(1050,117),(1110,99),(1180,90),(1280,95),(1345,122),(1350,180),(1335,240),(1300,283),(1180,300),(1060,300),(1015,260)]))]
save(gaze(K,G),'out/3-door-open.png')
for n,(cx,sc) in {'lips-meet':(545,.86),'part-small':(1378,.72)}.items(): save(gaze(mouth(K,cx,697,s=sc),G),f'out/3-door-{n}.png')
if __name__=='__main__':
    c=lambda f:cv2.resize(load(f)[330:640,340:700].astype(np.uint8),(1080,930),interpolation=cv2.INTER_CUBIC)
    save(np.hstack([c('out/3-open.png'),c('out/3-door-open.png'),c('out/3-door-part-small.png')])[:, ::1],'/private/tmp/claude-501/s/456546152358/scratchpad/m3.png')
