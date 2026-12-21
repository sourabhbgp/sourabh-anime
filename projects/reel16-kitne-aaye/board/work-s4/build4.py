# shot S4-4 (B4)
from lib4 import *
B=L('B4'); H,W=B.shape[:2]; O={'S4-4-cover-look':B}
def e4(n,hole): return lowmatch(B,reg(B,n,hole),hole)
M=[(210,330,300,388)]; F=[(152,190,340,322)]+M
f,_=faces(B,'f4-grid',(10,340,430),{'S4-4-aa':[(0,M)],'S4-4-o':[(1,M)],'S4-4-ee':[(2,M)],'S4-4-slip1':[(3,F)],'S4-4-slip2':[(4,F)],'S4-4-blink':[(5,F)]},(130,190,370,425),[(160,215,345,300),(212,335,300,388)])
hh=[(505,352,925,850)]; st=e4('e4-straight',[(0,330,500,1672)]+hh); hm=np.zeros((H,W),np.uint8); hm[345:850,505:]=1; hm=cv2.GaussianBlur(hm.astype(np.float32),(0,0),2.5); rgba=lambda i,m,p: cv2.imwrite(D+'layers/'+p,np.dstack([np.clip(i,0,255)[...,::-1],m*255]).astype(np.uint8))
rgba(st,hm,'S44-mummy-head-wool.png'); wool=lambda a:paste(a,st,hm)
HB=[(0,330,480,1672)]
O['S4-4-straight']=wool(take(B,st,HB,thr=26,close=35,grow=6,feather=6)[0]); O['S4-4-cover']=wool(B)
for k in ('aa','o','ee'): O['S4-4-'+k+'-wool']=wool(f['S4-4-'+k])
for k in ('aa','o','ee','blink'): O['S4-4-'+k+'-look']=f['S4-4-'+k]
O['S4-4-slip1']=wool(f['S4-4-slip1']); O['S4-4-slip2']=wool(f['S4-4-slip2'])
r=e4('e4-rise',[(0,330,520,1672)]+hh); O['S4-4-rise']=wool(take(B,r,[(0,330,520,1672)],excl=[(470,1100,941,1672)],thr=26,close=35,grow=6,feather=6)[0])
if __name__=='__main__':
    for k in O: save(O[k],D+'out/'+k+'.png')
    K=list(O); sheet([O[k] for k in ('S4-4-cover-look','S4-4-straight','S4-4-cover','S4-4-slip1','S4-4-slip2','S4-4-rise')],'a4.png',1000); sheet([O[k][340:770,10:900] for k in ('S4-4-aa-wool','S4-4-o-wool','S4-4-ee-look','S4-4-blink-look')],'b4.png',420)
