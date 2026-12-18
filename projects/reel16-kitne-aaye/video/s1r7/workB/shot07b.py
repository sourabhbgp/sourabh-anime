"""S1-07 r7b: r7 with only Papa's head changed. 795's drawing is out, the nod is half as deep with a half-way head before and after. stills | strip <out> <frames> [h] [box] | write. Run from the project root"""
import sys; B_=sys.argv[:]; sys.argv=['x','none']; sys.path.insert(0,'video/s1r7/workB'); import shot07 as s; from shot07 import *
# points on the two drawn heads (plate px = 310 + x/3.2, 360 + y/3.2): ear top, lobe, near lens, far lens, moustache end, chin, hair front, hair back
L1=np.float32([(262,518),(330,608),(425,513),(612,440),(598,568),(530,700),(575,358),(125,418)])/3.2+[310,360]; L2=np.float32([(264,518),(314,593),(416,561),(619,513),(582,623),(519,740),(614,418),(159,408)])/3.2+[310,360]
A,_=cv2.estimateAffinePartial2D(L1,L2,method=cv2.LMEDS); A=cv2.estimateAffinePartial2D(L1,L2,method=cv2.RANSAC,ransacReprojThreshold=50)[0]; ang=np.arctan2(A[1,0],A[0,0]); c1=L1.mean(0); c2=A[:,:2]@c1+A[:,2]
print('n1 to n2: %.1f degrees, middle of the head moves'%np.degrees(ang),(c2-c1).round(1),'fit error',np.abs((A[:,:2]@L1.T).T+A[:,2]-L2).mean().round(1))
def turn(t,c,to):          # turn by t about c, c goes to "to"
    R=np.float64([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); return np.hstack([R,(np.float64(to)-R@np.float64(c))[:,None]])
ZH={1:P((318,380),(530,380),(530,550),(492,582),(455,582),(392,556),(352,556),(318,540)),2:P((318,380),(530,380),(530,550),(487,574),(477,592),(470,595),(460,594),(392,556),(352,556),(318,540))}          # above collar and shoulder
def matte(r,w):          # the head alone: hair, face, neck; the collar is not in it
    b=(300,370,540,625); im=r[b[1]:b[3],b[0]:b[2]].clip(0,255).astype(np.uint8); im=cv2.resize(im,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); hd=HDm[id(r)]
    z=cv2.resize(ZH[w][b[1]:b[3],b[0]:b[2]],m.shape[::-1],interpolation=0); m[z>0]=cv2.GC_PR_BGD
    q=np.int32((hd-[b[0],b[1]])*3); cv2.fillPoly(m,[cv2.convexHull(q)],cv2.GC_PR_FGD); e=((q-q.mean(0))*.72+q.mean(0)).astype(np.int32); cv2.fillPoly(m,[cv2.convexHull(e)],cv2.GC_FGD); m[z==0]=cv2.GC_BGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK); a=((m==1)|(m==3)).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,EL(3)); n,l,st_,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(st_[1:,4])).astype(np.uint8); q,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a=cv2.drawContours(a*0,q,-1,1,-1)
    body=cv2.dilate(cv2.morphologyEx(a,cv2.MORPH_OPEN,EL(41)),EL(41)); a=a*body          # no long lines of the almirah
    tip=((im.astype(int).sum(2)<250)&(z>0)).astype(np.uint8)*cv2.dilate(cv2.morphologyEx(a,cv2.MORPH_OPEN,EL(41)),EL(31)); yy=np.arange(len(a))/3+b[1]; tip[((yy>413)&(yy<420))|((yy>427)&(yy<435))]=0; a=cv2.morphologyEx(np.maximum(a,tip),cv2.MORPH_CLOSE,EL(3))          # the ends of the curls
    o_=np.zeros((H,Wd),np.float32); o_[b[1]:b[3],b[0]:b[2]]=cv2.resize(a.astype(np.float32),(b[2]-b[0],b[3]-b[1]),interpolation=cv2.INTER_AREA); return o_
R1,R2=HD['n1'][0],HD['n2'][0]; HDm={id(R1):L1,id(R2):L2}; M1,M2=matte(R1,1),matte(R2,2)
COL=P((368,548),(392,552),(425,563),(447,575),(462,598),(440,620),(340,620),(345,580))          # the collar lies over the neck
big=lambda m,k:cv2.dilate((m>.05).astype(np.uint8),EL(k)).astype(np.float32)
def make(src,m,T,col):
    q1=cv2.warpAffine(src,T,(Wd,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(m,T,(Wd,H),flags=cv2.INTER_LINEAR)
    k1,k2=big(M1,13),big(M2,13); up=np.zeros((H,Wd),np.float32); up[:545]=1; up[545:584,470:]=1; hole=((k1*k2*up)>0).astype(np.uint8); w=G(np.where(up>0,k2,1.),1.)[:,:,None]; bg=R2*(1-w)+R1*w          # behind him: from the drawing where his head is not; at the neck the skin of n1
    f=cv2.inpaint(bg.clip(0,255).astype(np.uint8),hole,3,cv2.INPAINT_TELEA).astype(np.float32)
    c=G(col*(M1<.05),.5)[:,:,None]; a=a[:,:,None]; out=f*(1-a)+q1*a; return out*(1-c)+R1*c
q=lambda u:c1+(c2-c1)*u
HD['h']=make(R1,M1,turn(ang*.25,c1,q(.25)),COL); HD['d']=make(R2,M2,turn(-ang*.5,c2,q(.5)),COL*P((300,500),(418,500),(418,640),(300,640)))
for k in 'hd': HD[k]=(HD[k],piece(HD[k],HEADN,14))
#      as in 06, all the way down | toward the boy, listens ... half way | the nod | half way | listens
s.HEADT[:]=[(0,None),(793,'n1'),(849,'h'),(851,'d'),(858,'h'),(860,'n1')]
if __name__=='__main__':
    if B_[1]=='stills':
        for k in 'hd': cv2.imwrite(D7+f'out/F-07-{k}.png',still('p6',k).clip(0,255))
        z=lambda i:cv2.resize(i[360:620,310:540].clip(0,255).astype(np.uint8),None,fx=3.2,fy=3.2,interpolation=2); cv2.imwrite(B_[2],np.hstack([z(still('p6',k)) for k in ('n1','h','d')])); cv2.imwrite(B_[2].replace('.png','-m.png'),np.hstack([z(np.dstack([m*255]*3)) for m in (M1,M2)]))
    elif B_[1]=='strip': strip(fn7,[int(x) for x in B_[3].split(',')],B_[2],int(B_[4]) if len(B_)>4 else 640,eval(B_[5]) if len(B_)>5 else None)
    else: p='video/s1r7/S1-07-r7b.mp4'; assert not os.path.exists(p); write(p,757,900,fn7)
