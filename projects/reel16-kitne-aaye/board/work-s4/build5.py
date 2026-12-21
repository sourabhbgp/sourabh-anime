# shot S4-5 (B5)
from lib4 import *
B=L('B5'); H,W=B.shape[:2]; O={'S4-5-alone':B}
def pick(n,box,excl=None,thr=26,**k):
    e=lowmatch(B,reg(B,n,box),box); return take(B,e,box,excl=excl,thr=thr,**k)
if __name__=='__main__':
    kw=dict(close=11,opn=3,grow=1,feather=2,minpx=1500)
    O['S4-5-up'],m=pick('e5-up',[(0,200,392,1560)],excl=[(372,860,392,1300)],**kw)
    O['S4-5-out'],m=pick('e5-step',[(0,200,300,1560)],**kw)
    # her last look: head only, the necklace stays from the base
    # whole head and loose hair; the seam runs across plain neck skin and just above the base shoulders; base necklace put back on top
    hb=[(430,300,775,720)]; e=lowmatch(B,reg(B,'e5-look',hb),hb); f=440/900; q=lambda P:np.array([[420+x*f,320+y*f] for x,y in P],np.int32)
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[q([(30,-20),(700,-20),(700,560),(640,606),(575,614),(520,600),(498,640),(400,655),(330,655),(250,662),(165,622),(60,600),(30,400)])],1)
    m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6); o=paste(B,e,m)
    n=np.zeros((H,W),np.uint8); cv2.fillPoly(n,[q([(334,625),(352,625),(352,680),(320,680)])],1); cv2.fillPoly(n,[q([(462,592),(485,592),(481,625),(470,680),(455,680)])],1)
    dark=(B.max(2)<95)&(n>0); d=cv2.GaussianBlur(cv2.dilate(dark.astype(np.uint8),np.ones((2,2),np.uint8)).astype(np.float32),(3,3),.6); O['S4-5-look']=paste(o,B,d)
    for k in O: save(O[k],D+'out/'+k+'.png')
    sheet([O[k] for k in O],'a.png',1000); a=O['S4-5-look'][320:760,420:800]; b=B[320:760,420:800]; sheet([b,a],'z.png',900)
