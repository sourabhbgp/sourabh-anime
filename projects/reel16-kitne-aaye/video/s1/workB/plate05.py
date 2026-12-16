# S1-05: fixed plate (master + torso without bat and arm), rigid bat + fist, rough arm guides for six heights
import cv2,numpy as np,json,sys
from bat05 import batmask,wall
W='video/s1/workB/'; P='projects/reel16-kitne-aaye/'+W; C=(200,440,640,880)
im=cv2.imread('board/frames/S1-05.png').astype(np.float32); H,Wd=im.shape[:2]; pl=cv2.resize(cv2.imread(W+'out/05-plate.png'),(Wd,H)).astype(np.float32)
g=lambda q:cv2.cvtColor(q.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
Z=np.zeros((H,Wd),np.uint8); cv2.fillPoly(Z,[np.array([(272,700),(264,650),(264,560),(274,505),(300,445),(372,432),(440,470),(490,520),(545,455),(640,500),(640,560),(622,640),(600,668),(560,745),(583,800),(612,868),(600,905),(560,940),(548,985),(508,965),(483,983),(476,992),(475,1012),(483,1030),(489,1047),(500,1072),(530,1085),(520,1290),(440,1400),(362,1400),(345,900),(346,830),(326,820),(292,770)],np.int32)],255)
def plate():
    still=(cv2.dilate(Z,np.ones((25,25),np.uint8))==0).astype(np.uint8); cc,T=cv2.findTransformECC(g(im),g(pl),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,200,1e-6),still,5); p=cv2.warpAffine(pl,T,(Wd,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    ring=(cv2.dilate(Z,np.ones((9,9),np.uint8))>0)&(Z==0); d=np.abs(p-im).max(2)[ring]; print('plate ecc %.4f'%cc,T.round(4).tolist(),'ring',np.percentile(d,[50,90,97]).round())
    m=cv2.GaussianBlur(Z,(0,0),1.3).astype(np.float32)[:,:,None]/255; return im*(1-m)+p*m
DY=[150,112,74,38,0,-28]
def bat(dy):
    m=batmask((H,Wd))[:,:,None]; T=np.float32([[1,0,0],[0,1,dy]]); return cv2.warpAffine(im*m,T,(Wd,H)),cv2.warpAffine(m,T,(Wd,H))[:,:,None]
if __name__=='__main__':
    B=plate(); cv2.imwrite(W+'in/05-base.png',B.clip(0,255)); x,y,X,Y=C; J=[]; up=lambda q:cv2.resize(q[y:Y,x:X],(1254,1254),interpolation=cv2.INTER_LANCZOS4).clip(0,255); cv2.imwrite(W+'in/05m.png',up(im)); V=[]
    for dy in DY:
        G=B.copy(); el=np.array([306.,684+dy*.14]); w0,w1=np.array([371,594.+dy]),np.array([386,628.+dy]); ax=(w0+w1)/2-el; n=np.array([ax[1],-ax[0]])/np.hypot(*ax); n=n if n[1]<0 else -n
        def poly(p,c=(98,165,252)): q=[np.array(p,np.int32)]; cv2.fillPoly(G,q,c,cv2.LINE_AA)
        poly([(292,626),(353,626),(346,el[1]),(el[0]-22,el[1])]); cv2.line(G,(292,626),(int(el[0]-23),int(el[1])),(15,15,20),2,cv2.LINE_AA)
        a,b=el+n*25,el-n*24; poly([a,w0,w1,b]); cv2.circle(G,tuple(int(v) for v in el),24,(98,165,252),-1,cv2.LINE_AA); cv2.line(G,tuple(a.astype(int)),tuple(w0.astype(int)),(15,15,20),2,cv2.LINE_AA); cv2.line(G,tuple(b.astype(int)),tuple(w1.astype(int)),(15,15,20),2,cv2.LINE_AA)
        sl=np.zeros((H,Wd),np.uint8); cv2.fillPoly(sl,[np.array([(276,500),(366,470),(366,634),(330,636),(282,620)],np.int32)],255); sl=sl[:,:,None]/255.; G=G*(1-sl)+B*sl
        c,m=bat(dy); G=G*(1-m)+c; i=f'05-A{dy}'.replace('-28','m28'); cv2.imwrite(W+f'in/{i}.png',up(G)); V.append(cv2.resize(up(G),(420,420)))
        J.append(dict(id=i,out=P+f'out/{i}.png',aspect='1:1',refs=[P+f'in/{i}.png',P+'in/05m.png'],prompt="Image 1 is a rough paste-up of a 2D anime film frame: a father in a checked shirt holds a cricket bat by its blue grip. His bare right arm between the short sleeve and the fist is only a flat rough shape. Draw that arm properly and change nothing else: upper arm coming out of the sleeve at picture left, one elbow, bare forearm running into the wrist of the fist exactly where the fist is in image 1. Same arm thickness, same tan skin colour, one soft darker shade tone along its lower side, same clean ink outline as the arm in image 2. Natural, relaxed, one arm only. The fist, the blue grip, the bat, the sleeve, the shirt with its checks and buttons, the cupboard, the girl, the boy's hair all stay exactly at the same place and size as in image 1. No text."))
    json.dump(dict(jobs=J),open(W+'jobs-05.json','w'),indent=1); cv2.imwrite('/private/tmp/claude-501/s/366970917954/scratchpad/g05.png',np.vstack([np.hstack(V[:3]),np.hstack(V[3:])])); cv2.imwrite('/private/tmp/claude-501/s/366970917954/scratchpad/p05.png',B[430:1420,180:700].clip(0,255))
