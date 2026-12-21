# shot S4-3 (B3): head locked; faces; chest and collar for the breath; shoulder drop
from lib4 import *
B=L('B3'); H,W=B.shape[:2]; O={'S4-3-key':B}
F=[(95,120,500,430)]
f,al=faces(B,'f3-grid',(150,250,520),{'S4-3-blink':[(0,F)],'S4-3-eyesup':[(1,F)],'S4-3-stop':[(2,F)],'S4-3-press':[(3,F)],'S4-3-pressdown':[(4,F)],'S4-3-aa':[(5,F)]},(90,110,510,440),[(100,160,470,330)]); O.update(f)
box=[(0,700,941,1672)]; e=lowmatch(B,reg(B,'e3-breath',[(100,200,700,1500)]),[(100,200,700,1500)]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([[-9,480],[60,490],[95,560],[150,690],[215,760],[290,795],[345,790],[400,770],[430,900],[440,1000],[400,1010],[230,1090],[-9,1130]],np.int32)],1); O['S4-3-breath']=paste(O['S4-3-eyesup'],e,cv2.GaussianBlur(m.astype(np.float32),(0,0),3))
for n in ('e3-off1','e3-off'):
    hb=[(0,0,720,1672)]; e=lowmatch(B,reg(B,n,hb),hb); m=np.zeros((H,W),np.uint8)
    cv2.fillPoly(m,[np.array([[-9,-9],[745,-9],[745,640],[690,740],[630,790],[615,985],[480,1040],[455,1280],[-9,1280]],np.int32)],1); O['S4-3-'+n[3:]]=paste(B,e,cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5))
FB=[(110,60,450,330)]
g,_=faces(O['S4-3-off'],'f3b-grid',(130,320,470),{'S4-3-off-rest':[(0,FB)],'S4-3-off-aa':[(1,FB)],'S4-3-off-ee':[(2,FB)],'S4-3-off-bh':[(3,FB)],'S4-3-off-half':[(4,FB)],'S4-3-off-blink':[(5,FB)]},(100,60,460,350),[(150,110,430,200),(230,240,340,310)]); O.update(g)
if __name__=='__main__':
    for k in O: save(O[k],D+'out/'+k+'.png')
    sheet([O['S4-3-eyesup'],O['S4-3-breath'],np.abs(O['S4-3-eyesup']-O['S4-3-breath'])*2],'a3.png',900)
