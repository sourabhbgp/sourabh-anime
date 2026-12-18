from final import *
import json
from jobs1 import R,END
x,y,X,Y=Bx; up=lambda i:cv2.resize(i[y:Y,x:X],(1254,1254),interpolation=cv2.INTER_CUBIC)
sl=rd('out/F-slip.png'); en=rd('in/p558.png'); S('in/slip2-a.png',up(sl)); S('in/slip2-b.png',up(en))
# where arm and hand go: thick orange stroke on a pale copy (a map, not a picture)
g=sl*.45+255*.55; s=(800,985); e=(632,1108); w=(498,1000); t=(430,975)
for c,d in (((60,60,60),5),((90,160,255),0)):
    for a,b,k in ((s,e,70),(e,w,52),(w,t,56)): cv2.line(g,a,b,c,k+d*2,cv2.LINE_AA)
cv2.ellipse(g,(415,975),(48,36),0,0,360,(60,60,60),-1,cv2.LINE_AA); cv2.ellipse(g,(415,975),(43,31),0,0,360,(90,160,255),-1,cv2.LINE_AA); S('in/slip2-map.png',up(g))
p="Edit image 1, a crop of a 2D anime film frame: a father holds the top of the handle of an upright cricket bat; his son, kneeling on the right in a navy t-shirt, has his near hand, the LEFT one, loosely open on the shoulder of the blade, at the top of the wood. Image 2 is the same scene a moment LATER: this hand lies flat and open lower down on the front of the blade. Draw the moment exactly BETWEEN the two: the hand is sliding down the wood. Change ONLY the son's near arm, its hand and its sleeve. The hand is on the front of the blade, half way between its height in image 1 and its height in image 2, so there is a clear piece of bare wood above it, as high as the hand itself; the palm lies lightly on the wood, we see the BACK of the hand, the four fingers long and loosely open, pointing left across the blade, the thumb relaxed on top, pointing up and to the left. The elbow has sunk half way to its place in image 2, lower and further right than in image 1; the forearm slopes only gently up to the hand; the same shoulder, the yellow trimmed sleeve half way too."
q=" Image 3 is only a rough MAP of where this arm goes: the orange stroke shows hand, forearm, elbow and upper arm. Follow its position, do not copy its look."
r=" The far arm is behind: its elbow, its yellow trimmed sleeve and its four fingertips at the left edge of the blade stay exactly where they are in image 1, and more of this yellow sleeve band can be seen above the near forearm, as in image 2. One thumb, four fingers, the same hand size. Where the arm was, continue the father's dark trousers, the wood and the navy t-shirt. Everything else stays exactly as in image 1, same place, same size, every line: the bat, the father, his fist, his watch hand on the shoulder, the son's face, hair and collar, the girl, the ball, the room."+END
J=[dict(id='b5-slip2a',out=R+'out/slip2a.png',aspect='1:1',refs=[R+'in/slip2-a.png',R+'in/slip2-b.png'],prompt=p+r),dict(id='b5-slip2b',out=R+'out/slip2b.png',aspect='1:1',refs=[R+'in/slip2-a.png',R+'in/slip2-b.png',R+'in/slip2-map.png'],prompt=p+q+r)]
json.dump(dict(jobs=J),open('jobs-5.json','w'),indent=1)
