"""S1-05 r6 stills: Papa's hand comes in (bat at 150), both lift (141, 131), his fingers open and slide (131); only the arm that moves comes from a drawing"""
from base import *
G5=(140,600,900,1360); OUT=lambda n:N+f'out/{n}.png'; X={}
q={150:rd('in/p552.png'),141:rd(N+'in/q141.png'),131:rd(N+'in/q131.png')}; n={d:rd(N+f'in/n{d}.png') for d in (150,141,131)}; h0=F('hold0')
# Papa's hand, on r5's open-hand picture
PA=poly([(255,600),(420,600),(420,680),(520,690),(520,850),(260,850)])
for k in ('pa','pb'):
    r=reg(OUT(k),h0,G5,1-PA,k); r=match(r,h0,G5,False); X[k]=zone(h0,r,grow(np.abs(r-h0).max(2),PA*(poly([(255,600),(402,600),(402,850),(255,850)]) if k=='pa' else 1),20,11,200),1.3)
# the boy's near arm: round him everything from r4's plate
ARM=poly([(340,735),(490,735),(735,985),(745,960),(800,975),(862,960),(862,1280),(590,1280),(560,1180),(384,1180),(384,884),(340,884)]); MV=poly([(330,740),(560,740),(860,930),(860,1300),(480,1300),(480,1180),(330,1180)]); FAR=poly([(345,950),(392,950),(392,1125),(345,1125)])
def boy(k,d):
    """n[d] (bat and Papa final) + his body and arms from the drawing; on the blade only the hand itself"""
    r=reg(OUT(k),q[d],G5,1-MV,k); r=match(r,q[d],G5,False); z=grow(np.abs(r-q[d]).max(2),ARM,16,13,150)
    bm=cv2.dilate((np.abs(n[150]-n[131]).max(2)>6).astype(np.uint8),EL(3))*0; w=np.zeros((H,Wd),np.uint8); cv2.fillPoly(w,[np.int32([(374,884),(404,850),(452,850),(472,880),(472,1290),(374,1290)])-[0,150-d]],1)      # the blade
    sk=((r[...,2]>185)&(r[...,2]-r[...,0]>96)&(r[...,2]-r[...,1]>66)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,EL(5)); sk=cv2.dilate(cv2.morphologyEx(sk,cv2.MORPH_CLOSE,EL(7)),EL(7)); w[640:905,330:500]=1; w[640:866,500:560]=1; z=np.where(w>0,np.maximum(z*sk,sk*ARM),z); base=q[d].copy()
    base=zone(base,n[d],cv2.dilate(w*(np.arange(H)[:,None]>884-(150-d)),EL(3))*(1-poly([(340,900),(378,900),(378,1130),(340,1130)])),.8); return room6(zone(base,r,z,1.3),r,q[d])
def room6(o,r,p):
    import final as ff; s=ff.p552; ff.p552=p; o=ff.room(o,r); ff.p552=s; return o
for k,d in (('pull141b',141),('pull131b',131),('op1',131),('op2',131),('op3',131),('sl1b',131),('sl2b',131)): X[k]=boy(k,d)
# the sister's arm at her side (S1-04 ends like that)
HS=(10,800,570,1360); SZ=poly([(50,950),(345,950),(345,1359),(50,1359)]); p=q[150]
def sis(n):
    h=F('hold'); r=match(reg(OUT(n),h,HS,1-poly([(60,950),(330,950),(330,1190),(60,1190)]),n),h,HS,False); return zone(p,r,grow(np.abs(r-p).max(2),SZ,20,11,120),.8)
X['sis']=sis('sis2b')
for k,i in X.items(): S(N+f'out/F-{k}.png',i)
