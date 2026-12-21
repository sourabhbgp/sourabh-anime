"""E3: the boy's foreground (fist, forearm, shawl left edge, all to the right of it) in front of Papa. Traced left
outline, then snapped to the ink: everything outside that is reachable without crossing ink is dropped."""
import sys; sys.path.insert(0,'..')
from lib import *
E=load('E3-empty.png');H,W=E.shape[:2]
L=[(382,565),(372,571),(368,593),(362,620),(337,621),(320,629),(317,647),(310,667),(309,683),(312,700),(311,727),(309,737),(297,777),(280,823),(263,877),(253,887),(237,917),(229,957),(222,1031)]
poly=np.array(L+[(222,H-1),(W-1,H-1),(W-1,0),(int(.53*W),0),(int(.53*W),470),(400,560)],np.int32)
p=np.zeros((H,W),np.uint8);cv2.fillPoly(p,[poly],1)
big=cv2.dilate(p,np.ones((15,15),np.uint8));core=cv2.erode(p,np.ones((13,13),np.uint8))
ink=(E.mean(2)<62).astype(np.uint8)
free=((1-ink)&(1-core)).astype(np.uint8)
n,lab=cv2.connectedComponents(free,connectivity=4)
outs=set(np.unique(lab[(big==0)&(free>0)]))-{0}
bg=np.isin(lab,list(outs)).astype(np.uint8)
m=((big>0)&(bg==0)).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
m[674:699,298:310]=0;m[604:621,338:359]=0;m[1035:]=1
cv2.imwrite('masks/E3-boy.png',(feather(m,1)*255).astype(np.uint8))
o=E.copy();o[m==0]=o[m==0]*.25+np.array([0,190,0])*.75
from PIL import Image
Image.fromarray(o[540:1090,200:480].astype(np.uint8)).resize((560,1100)).save('/private/tmp/claude-501/s/020320484263/scratchpad/g4.jpg',quality=90)
