from key import *
r=rd(F+'S2-hall-left.png')[:,:,:3]; L=r.copy()
def paste(sheet,box,s,x,y,pre=None):
    c,d,m=flat(sheet,box,16); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); m=cv2.resize(m,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_NEAREST)
    ys,xs=np.nonzero(m); X=xs+x; Y=ys+y; ok=(X>=0)&(X<W)&(Y>=0)&(Y<H); L[Y[ok],X[ok]]=c[ys[ok],xs[ok]]
P=lambda pts,col:(cv2.fillPoly(L,[np.array(pts,np.int32)],col),cv2.polylines(L,[np.array(pts,np.int32)],True,(20,20,20),4))
# the boy behind the far end of the table
P([(150,1029),(150,900),(200,850),(370,850),(425,900),(430,1029)],(75,40,25)); paste('S1-lead',(1218,90,1668,700),.60,140,545)
# the sister on the rug at Papa's knees
paste('S1-sister-evening',(820,170,1215,845),.46,425,850)
# Papa on the sofa, nearer to us than she is
P([(690,600),(820,590),(915,680),(935,1040),(690,1060),(670,800)],(170,145,135)); P([(640,1060),(930,1030),(935,1300),(800,1420),(690,1400),(625,1200)],(45,40,50))
P([(675,720),(745,720),(715,960),(690,1060),(632,1040)],(170,145,135)); P([(634,1040),(690,1060),(650,1150),(590,1215),(530,1225),(560,1160)],(110,165,240))
paste('S2-papa-kurta',(612,20,805,225),1.32,625,335)
b=cv2.imread(F+'S2-cup.png').astype(np.float32)[280:740,1105:1635]; b=cv2.resize(b,(150,80)); dm=(np.abs(b-b[2,2]).max(2)>16); s_=L[1045:1125,170:320]; s_[dm]=b[dm]
wr('layout-02.png',L)
