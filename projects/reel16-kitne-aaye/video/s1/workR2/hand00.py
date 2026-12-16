# Papa's hand of H2-01, unchanged line for line, warm skin: mask + graded pixels, and a rough guide for the bare forearm
import cv2,numpy as np
W='video/s1/workR2/'; H2=cv2.imread('board/frames/H2-01.png').astype(np.float32)
def hand():
    h=cv2.cvtColor(H2.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(int); b,g,r=[H2[...,i] for i in range(3)]
    s=((r-b>55)&(r>140)&(r-g>38)).astype(np.uint8); z=np.zeros_like(s); z[300:645,440:735]=1; s*=z
    s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(s)
    s=np.isin(l,[i for i in range(1,n) if st[i,4]>250]).astype(np.uint8); s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(5,5)))
    c,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros_like(s); cv2.drawContours(m,[k for k in c if cv2.contourArea(k)>300],-1,1,-1)
    m=cv2.dilate(m,cv2.getStructuringElement(2,(5,5)))
    return m
def graded(ref,m):
    sk=lambda im,box:np.median(im[box[1]:box[3],box[0]:box[2]].reshape(-1,3),0)
    a=sk(H2,(540,380,620,430)); return np.clip(H2*(ref/a),0,255),a
if __name__=='__main__':
    a=cv2.resize(cv2.imread(W+'out/00-a.png'),(941,1672),interpolation=cv2.INTER_CUBIC).astype(np.float32); ref=np.median(a[400:450,500:600].reshape(-1,3),0); m=hand(); g,o=graded(ref,m); print('skin',o,'->',ref)
    G=a.copy(); br=np.median(a[700:760,480:560].reshape(-1,3),0)
    cv2.fillPoly(G,[np.array([(478,395),(600,375),(660,430),(705,520),(690,600),(640,650),(570,672),(490,650),(440,560),(445,470)],np.int32)],br.tolist(),cv2.LINE_AA)
    cv2.fillPoly(G,[np.array([(428,120),(580,150),(600,240),(652,335),(498,345),(445,250)],np.int32)],ref.tolist(),cv2.LINE_AA)
    for p in ([(428,130),(440,240),(499,340)],[(580,150),(605,240),(654,335)]): cv2.polylines(G,[np.array(p,np.int32)],False,(15,15,20),3,cv2.LINE_AA)
    k=m[:,:,None].astype(np.float32); G=G*(1-k)+g*k; cv2.imwrite(W+'in/00-guide.png',G.clip(0,255)); cv2.imwrite(W+'in/00-hand-mask.png',m*255)
    cv2.imwrite('/private/tmp/claude-501/s/891374620254/scratchpad/d.png',np.hstack([G[60:760,330:800],(H2*k+np.array([90,200,90])*(1-k))[60:760,330:800]]).clip(0,255))
