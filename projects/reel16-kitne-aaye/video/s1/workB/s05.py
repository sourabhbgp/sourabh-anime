import sys; from common import *; from feats import patch,put; import plate05 as p5; from bat05 import wall
def build():
    B=p5.plate(); L={}; x,y,X,Y=p5.C; H,Wd=B.shape[:2]; tot,_=wall(p5.im); ww=cv2.GaussianBlur(tot.astype(np.float32)/255,(0,0),1.2)[:,:,None]; grade=lambda q:q*(1+(np.array([1.07,1.,.935],np.float32)-1)*ww)
    for dy in p5.DY:
        n=f'05-A{dy}'.replace('-28','m28'); s=cv2.resize(rd(W+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=B[y:Y,x:X]
        c,m=p5.bat(dy); z=np.zeros((Y-y,X-x),np.uint8); cv2.fillPoly(z,[(np.array([(281,596),(368,560+min(0,dy)),(384,540+dy) if dy<40 else (384,600),(396,560+dy),(396,650+dy),(345,max(722,650+dy)),(312,722),(280,700),(278,640)])-[x,y]).astype(np.int32)],255)
        still=(cv2.dilate(z,np.ones((13,13),np.uint8))==0)&(m[y:Y,x:X,0]<.01); cc,T=cv2.findTransformECC(p5.g(b),p5.g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,400,1e-6),still.astype(np.uint8),5); s=cv2.warpAffine(s,T,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        # skin of the redrawn arm = skin of the rigid fist
        f=(m[y:Y,x:X,0]>.99); sk=lambda q,k:np.median(q[k],0); fs=np.zeros_like(f); fs[int(560+dy-y):int(600+dy-y),378-x:400-x]=True; d=sk(c[y:Y,x:X],fs&f)-sk(s,fs&f); k=np.exp(-(((s-sk(s,fs&f))**2).sum(2))/(2*45**2))[:,:,None]; s=s+d*k
        # cupboard behind the arm: back to the plate's colour
        q=((150-120,240),); cs=np.median(s[200:235,15:40].reshape(-1,3),0); cb=np.median(b[200:235,15:40].reshape(-1,3),0); k=np.exp(-(((s-cs)**2).sum(2))/(2*18**2))[:,:,None]; s=s+(cb-cs)*k
        zz=cv2.GaussianBlur(z,(0,0),1.2).astype(np.float32)[:,:,None]/255; o=B.copy(); o[y:Y,x:X]=b*(1-zz)+s*zz; o=o*(1-m)+c; L[dy]=grade(o); print(n,'ecc %.4f'%cc,T[:,2].round(1),'skin',d.round(),'cup',(cb-cs).round())
    for n in ('P0','P1','P2'): L[n]=patch('05-'+n,'05p',[(503,443,44,29,-22)],1.)
    L['PB']=patch('05-PB','05p',[(456,406,24,17,-18),(513,381,20,17,-18)],.8)
    L['B0']=patch('05-B0','05b',[(626,838,27,23,8)],1.); L['S0']=patch('05-S0','05s',[(257,813,21,27,0)],1.)
    return L
L=build()
#            B    a        t        a   b              en      t     ran      s     ke        b     aa       d
MOUTH=[(0,'P0'),(248,'P2'),(251,'P1'),(253,'P2'),(256,'P0'),(263,None),(267,'P1'),(269,'P2'),(273,None),(277,None),(280,'P0'),(282,'P2'),(287,'P1'),(290,None)]
EYES=[(0,0),(259,'PB'),(262,0)]
BAT=[(0,150),(257,112),(263,74),(269,38),(275,0),(282,-28)]
def fn(f):
    im=L[st(BAT,f)].copy(); m=st(MOUTH,f); e=st(EYES,f)
    if m: put(im,L[m])
    if e: put(im,L[e])
    if f>=271: put(im,L['S0'])
    if f>=279: put(im,L['B0'])
    return sharp(cam(im,1+.03*ease((f-237)/67.*.9+.05),440,620))
if __name__=='__main__':
    if sys.argv[1]=='strip': strip(fn,[int(x) for x in sys.argv[3].split(',')],sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 640,eval(sys.argv[5]) if len(sys.argv)>5 else None)
    else: write('video/s1/shots/S1-05.mp4',237,304,fn)
