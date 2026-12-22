"""his four thinking faces and the wet look on the locked head of S4-3a"""
import sys; sys.path.insert(0,'/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board/work-s4')
from lib4 import *
S='/private/tmp/claude-501/s/867099455342/scratchpad/'; os.makedirs('work-s4k/out',exist_ok=True)
BASE=load('work-s4/out/film/S4-3a.png'); b=BASE[140:780,130:770].copy(); R=lambda n:load(f'work-s4k/reg/{n}.png')
Z=320/750; P=lambda x,y:(160+x*Z,210+y*Z)
def bigger(a,c0,r0,c1,k,box,ex=5):
    """the same iris drawn k times bigger at c1, only inside the eye opening"""
    x0,y0,x1,y1=box; p=a[y0:y1,x0:x1]; mx,mn=p.max(2),p.min(2); white=(mn>140)&(mx-mn<35)
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); d0=np.hypot(xx-c0[0],yy-c0[1])
    pts=np.argwhere(white|((d0<r0-1)&(mx>75)))[:,::-1].astype(np.int32); n,l,s,_=cv2.connectedComponentsWithStats((white|((d0<r0)&(mx>75))|((d0<r0+1)&(yy>c0[1]-12))).astype(np.uint8),8)
    big=1+int(np.argmax(s[1:,4])); hull=cv2.convexHull(np.argwhere(l==big)[:,::-1].astype(np.int32)); m=np.zeros(p.shape[:2],np.uint8); cv2.fillConvexPoly(m,hull,1)
    wcol=np.median(p[white&(mn>200)],0); up=4
    # clean opening: white everywhere, shade under the lid kept from the picture where there was no iris
    clean=p.copy(); disc=(d0<r0+ex)&(m>0); clean[disc]=wcol
    H,W=p.shape[:2]; Y,X=np.mgrid[0:H*up,0:W*up].astype(np.float32); X=(X+.5)/up-.5+x0; Y=(Y+.5)/up-.5+y0
    src=cv2.remap(a.astype(np.float32),c0[0]+(X-c1[0])/k,c0[1]+(Y-c1[1])/k,cv2.INTER_CUBIC); dd=np.hypot(X-c1[0],Y-c1[1]); al=np.clip((r0*k+1.2-dd)*2+.5,0,1)[...,None]
    line=np.clip(1.6-np.abs(dd-(r0*k)),0,1)[...,None]; src=src*(1-line)+np.array([22,16,16],np.float32)*line
    big4=cv2.resize(clean,(W*up,H*up),interpolation=cv2.INTER_CUBIC)*(1-al)+src*al; new=cv2.resize(np.clip(big4,0,255),(W,H),interpolation=cv2.INTER_AREA)
    mf=cv2.GaussianBlur(m.astype(np.float32),(3,3),.6)[...,None]; a=a.copy(); a[y0:y1,x0:x1]=p*(1-mf)+new*mf; return a
def spot(a):
    m=np.zeros((2560,2560),np.float32); cv2.ellipse(m,(int(442*4),int(326.7*4)),(24,23),0,0,360,1,-1,cv2.LINE_AA); m=cv2.resize(m,(640,640),interpolation=cv2.INTER_AREA)[...,None]; return a*(1-m)+np.array((250,250,250),np.float32)*m
def up(n):
    a=R(n); a=bigger(a,P(267,187),52*Z,P(261,196),1.30,(185,255,310,345)); return spot(bigger(a,P(635,286),49*Z,P(634,296),1.30,(365,300,475,385),11))
def put(e,boxes,fe=3):
    o=b.copy()
    for bx in boxes:
        m=np.zeros(b.shape[:2],np.float32); x0,y0,x1,y1=bx; m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),fe); rim=(m>.05)&(m<.6)&(np.abs(b-e).max(2)<30); g=(b[rim].mean(0)+1)/(e[rim].mean(0)+1); print('   gain',g.round(3)); o=o*(1-m[...,None])+np.clip(e*g,0,255)*m[...,None]
    return o
EY=[(165,212,492,440)]; MO=[(232,462,322,528)]
if __name__=='__main__':
    O={'3m':put(up('D-t2-1'),EY+MO),'3n':put(up('D-t2-2'),EY+MO),'3o':put(R('A-t2-3'),EY+MO),'3p':put(R('A-t2-4'),EY+MO),'3q':put(R('B-t1-3'),EY+MO)}
    for k,o in O.items(): f=BASE.copy(); f[140:780,130:770]=o; save(f,f'work-s4k/out/S4-{k}-raw.png')
    sheet([b]+list(O.values())[:2],'p1.png',800); sheet(list(O.values())[2:],'p2.png',800)
    import shutil
    for n in ('p1','p2'): shutil.move(SP+n+'.png',S+n+'.png') if os.path.exists(SP+n+'.png') else None
