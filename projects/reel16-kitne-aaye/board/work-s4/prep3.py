from lib4 import *
import prep
cv2.imwrite(D+'B4.png',prep.grade(cv2.imread(D+'m4-t1.png'),keep=[(500,350,941,800)]))
# seated guide: picture 4 (he upright, she looking at him) scaled so that her head sits on her head of picture 2
b2=cv2.imread(D+'B2.png'); b4=cv2.imread(D+'B4.png'); k=.80; src=(700,640); dst=(665,560)   # her nose, rough
M=np.float32([[k,0,dst[0]-k*src[0]],[0,k,dst[1]-k*src[1]]]); g=cv2.warpAffine(b4,M,(941,1672),flags=cv2.INTER_AREA); m=cv2.warpAffine(np.full(b4.shape[:2],255,np.uint8),M,(941,1672))
m[1250:]=0; o=np.where(m[...,None]>250,g,b2); cv2.imwrite(D+'g2.png',o)
# hands sheet: six crops, needles crossed
c=[('B1',540,1330,330),('B2',470,980,330),('B3',611,700,330),('B4',540,1190,400),('B5',420,820,360)]
S=np.full((1024,1536,3),255,np.uint8)
for i,(n,x,y,w) in enumerate(c):
    a=cv2.imread(D+n+'.png')[y:y+w,x:x+w]; assert a.shape[:2]==(w,w),(n,a.shape); S[(i//3)*512+4:(i//3)*512+508,(i%3)*512+4:(i%3)*512+508]=cv2.resize(a,(504,504),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(D+'hands-in.png',S)
def cr(n,o,x,y,w): a=cv2.imread(D+n+'.png')[y:y+w,x:x+w]; assert a.shape[0]==a.shape[1],a.shape; cv2.imwrite(D+o+'.png',cv2.resize(a,(1024,1024),interpolation=cv2.INTER_CUBIC))
cr('B4','f4',10,340,430); cr('e3-off','f3b',130,320,470)
