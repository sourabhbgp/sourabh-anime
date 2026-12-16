# S1-06: rough guides for the bat being pushed home (offsets to the right), crop 80..660 x 330..910; plus the jobs
import cv2,numpy as np,json
W='video/s1/workB/'; P='projects/reel16-kitne-aaye/'+W; C=(80,330,660,910)
im=cv2.imread('board/frames/S1-06.png').astype(np.float32); H,Wd=im.shape[:2]
def poly(p,f=0.): z=np.zeros((H,Wd),np.uint8); cv2.fillPoly(z,[np.array(p,np.int32)],255,cv2.LINE_AA); z=z.astype(np.float32)/255; return cv2.GaussianBlur(z,(0,0),f)[:,:,None] if f else z[:,:,None]
hair=poly([(352,460),(352,440),(365,428),(385,415),(410,407),(440,405),(470,408),(490,425),(490,600),(380,600),(350,520)])
bat=np.maximum(poly([(117,384),(122,377),(420,376),(441,388),(552,388),(554,408),(441,409),(430,418),(121,418),(117,408)]),poly([(180,392),(192,382),(225,384),(250,408),(255,430),(268,440),(266,456),(246,466),(234,470),(230,452),(205,432),(182,408)]))
old=poly([(176,380),(258,380),(275,440),(325,530),(300,575),(262,520),(225,460),(178,410)])
def guide(dx):
    g=im.copy(); 
    wall=np.median(im[360:372,95:115].reshape(-1,3),0); top=im[418:440,100:116].mean(1)
    for y in range(374,418): g[y,112:560]=np.where(im[y,112:560,:].mean(1)[:,None]>=0,im[370,112:560],0)
    for y in range(418,580): g[y,176:330]=g[y,176:330]*(1-old[y,176:330])+(im[y,130:131])*old[y,176:330]
    T=np.float32([[1,0,dx],[0,1,0]]); bb=cv2.warpAffine(im*bat,T,(Wd,H)); mm=cv2.warpAffine(bat,T,(Wd,H))[:,:,None]
    g=g*(1-mm)+bb; g=g*(1-hair)+im*hair
    arm=[(238+dx,470),(268+dx,456),(330,530),(318,545),(298,568)]
    z=poly(arm); g=g*(1-z)+np.array([92,160,250.])*z; cv2.polylines(g,[np.array([arm[0],(262+dx*.6,525),arm[-1]],np.int32)],False,(15,15,20),2,cv2.LINE_AA); cv2.polylines(g,[np.array([arm[1],arm[2]],np.int32)],False,(15,15,20),2,cv2.LINE_AA)
    sl=poly([(296,570),(304,545),(322,534),(345,540),(380,560),(380,640),(330,640)]); return g*(1-sl)+im*sl
x,y,X,Y=C; J=[]; up=lambda q:cv2.resize(q[y:Y,x:X],(1254,1254),interpolation=cv2.INTER_LANCZOS4).clip(0,255)
cv2.imwrite(W+'in/06a.png',up(im))
for dx in (62,40,18):
    cv2.imwrite(W+f'in/06g{dx}.png',up(guide(dx)))
    J.append(dict(id=f'06-A{dx}',out=P+f'out/06-A{dx}.png',aspect='1:1',refs=[P+f'in/06g{dx}.png',P+'in/06a.png'],prompt="Image 1 is a rough cut-and-paste of a 2D anime film frame; image 2 is the finished frame a moment later. Redraw image 1 as a clean finished drawing in exactly the style, line weight, flat cel colours and light of image 2. Keep from image 1 the exact place and size of the cricket bat lying on top of the green cupboard, of the hand with the watch pushing it along (left hand, back of the hand to us, palm flat on the wood, same drawing as image 2) and of the wrist. Draw his bare left forearm naturally and solidly, one arm, the same thickness as in image 2, from that wrist down to the elbow inside his short checked sleeve, with the soft shadow of that arm on the cupboard door. Clean the wall, the cupboard's straight top edge and its doors where the paste is rough: the empty top of the cupboard at the left of the bat is plain. His hair is in front of the bat. Everything else (head, smile, shirt, cupboard, handle, door frame) stays exactly at the same place and size as in image 2. No text."))
json.dump(dict(jobs=J),open(W+'jobs-06.json','w'),indent=1); cv2.imwrite('/private/tmp/claude-501/s/366970917954/scratchpad/g06.png',np.hstack([cv2.resize(cv2.imread(W+f'in/{n}.png'),(620,620)) for n in ('06g62','06g18','06a')]))
