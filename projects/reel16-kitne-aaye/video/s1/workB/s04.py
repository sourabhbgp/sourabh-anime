import sys; from common import *; from feats import patch,put
def aa(shape,draw,S=4):
    z=np.zeros((shape[0]*S,shape[1]*S),np.uint8); draw(z,S); return cv2.resize(z,(shape[1],shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255
def build():
    b=rd('board/frames/S1-04.png'); L={'base':b}; H,Wd=b.shape[:2]
    for n in ('S0','S1','S3','S4'): L[n]=patch('04-'+n,'04s',[(285,630,43,44,0),(313,601,19,13,0),(291,677,15,7,0)],1.2)
    L['SB']=patch('04-SB','04s',[(233,538,41,42,0),(319,529,22,43,0)],1.)
    L['B1']=patch('04-B1','04b',[(641,660,48,33,4)],1.2); L['BB']=patch('04-BB','04b',[(679,563,44,36,0),(593,563,20,36,0)],1.)
    # the ball: one rigid layer, the palm it hid, and the fingers that stay in front of it
    e=lambda dx,dy:(lambda z,S:cv2.ellipse(z,(int((374.2)*S),int((681)*S)),(int((44.3+dx)*S),int((48+dy)*S)),0,0,360,255,-1,cv2.LINE_AA)); disc=aa((H,Wd),e(0,0)); inner=aa((H,Wd),e(-3,-3))
    F=np.array([(406.5,661),(408.5,655),(414,653.5),(425,661),(433,672),(436,690),(434.5,701),(429.5,716),(429,730),(413,730),(411.5,716),(404,713),(397,705),(396,699.5),(401,696),(409,697.5),(414,696),(404,686),(402,681),(404,676.5),(409,675),(419,678),(410,668)])
    fg=aa((H,Wd),lambda z,S:cv2.fillPoly(z,[((F+.5)*S).astype(np.int32)],255,cv2.LINE_AA)); f2=cv2.GaussianBlur(cv2.dilate(fg[:,:,0],np.ones((6,6))),(0,0),1.)[:,:,None]; yel=np.median(b[668:700,384:396].reshape(-1,3),0); print('yellow',yel); ball=b*(1-f2)+yel*f2; k=np.clip(f2*1.2,0,1)*(disc-inner); ball=ball*(1-k)+12*k
    palm=b*(1-disc)+np.array([66,112,188.])*disc
    top=aa((H,Wd),lambda z,S:cv2.rectangle(z,(0,0),(Wd*S,int(684*S)),255,-1)); wall=np.array(np.median(b[610:625,400:440].reshape(-1,3),0)); up=disc*top*(1-aa((H,Wd),lambda z,S:cv2.fillPoly(z,[(np.array([(332,676),(345,712),(374,728),(404,716),(416,690),(412,664),(330,664)])*S).astype(np.int32)],255)))
    palm=palm*(1-up)+wall*up                                       # upper half of the old place: the cupboard, lower half: the hollow of the hand
    x,y,X,Y=315,590,445,745; L['ball']=(x,y,X,Y,palm[y:Y,x:X],ball[y:Y,x:X],disc[y:Y,x:X],fg[y:Y,x:X],b[y:Y,x:X].copy()); return L
L=build()
#            bh        ai       ya                         ek        k         o         v         er
MOUTH=[(0,'S0'),(195,'S1'),(198,'S3'),(200,None),(206,'S1'),(209,'S0'),(211,'S3'),(217,'S1'),(219,'S0'),(221,'S4'),(227,'S1'),(228,None),(232,'S3'),(235,'S1'),(238,'S0')]
HOP={203:7,204:13,205:17,206:18,207:16,208:9}
def fn(f):
    im=L['base'].copy(); m=st(MOUTH,f); h=HOP.get(f,0)
    if m: put(im,L[m])
    if 239<=f<242: put(im,L['SB'])
    if f<214: put(im,L['B1'])
    if 218<=f<221: put(im,L['BB'])
    if h:
        x,y,X,Y,p,b,d,fg,o=L['ball']; T=np.float32([[1,0,0],[0,1,-h]]); w=lambda q:cv2.warpAffine(q,T,(X-x,Y-y),borderMode=cv2.BORDER_REPLICATE); a=w(d)[:,:,None]; c=im[y:Y,x:X]; r=c*(1-d)+p*d; r=r*(1-a)+w(b)*a; im[y:Y,x:X]=r*(1-fg)+o*fg
    return sharp(cam(im,1+.032*ease((f-192)/57.*.9+.05),470,640))
if __name__=='__main__':
    if sys.argv[1]=='strip': strip(fn,[int(x) for x in sys.argv[3].split(',')],sys.argv[2],int(sys.argv[4]) if len(sys.argv)>4 else 640,eval(sys.argv[5]) if len(sys.argv)>5 else None)
    else: write('video/s1/shots/S1-04.mp4',192,249,fn)
