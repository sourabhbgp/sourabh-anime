# shot S4-2 (B2) : room, Mummy's body, hands and knitting locked; his body per drawing; faces features only
from lib4 import *
B=L('B2'); H,W=B.shape[:2]; O={}
knit=reg(B,'e2-knit',[(480,1040,941,1672)]); BK,_=take(B,lowmatch(B,knit,[(480,1040,941,1672)]),[(500,1090,920,1640)],close=41,grow=5)
save(BK,D+'layers/S42-base.png'); B=BK
HIS=[(0,340,545,1672)]; NOT=[(470,985,941,1672),(545,340,941,1672)]
def pose(n,base=B,boxes=HIS,excl=NOT):
    e=lowmatch(base,reg(base,n,boxes),boxes); return take(base,e,boxes,excl=excl,thr=16,close=61,grow=9,feather=5)[0]
if __name__=='__main__':
    O['S4-2-key']=B
    # upright beside her: her body and arm are really different here, so this drawing is a base of its own; the tilt is him alone over it
    hole=HIS+[(430,320,941,1100)]; S=lowmatch(B,reg(B,'e2-seated3',hole),hole); O['S4-2-seated']=S
    e=lowmatch(S,reg(S,'e2-tip1b',[(0,340,462,1200)]),[(0,340,462,1200)],s=60); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([[-9,345],[430,345],[466,640],[455,760],[440,1100],[455,1190],[545,1300],[565,1690],[-9,1690]],np.int32)],1)
    O['S4-2-tip1']=paste(S,e,cv2.GaussianBlur(m.astype(np.float32),(0,0),3))
    for k in ('tip2','held','sink1'): O['S4-2-'+k]=pose('e2-'+k)
    brown(O['S4-2-seated'],(353,637)); brown(O['S4-2-tip1'],(407,738)); brown(O['S4-2-tip2'],(409,807))
    O['S4-2-seated']=bags(O['S4-2-seated'],[(277,638,25,19,2),(353,638,21,18,0)]); O['S4-2-tip1']=bags(O['S4-2-tip1'],[(341,727,24,19,14),(407,737,17,16,8)]); O['S4-2-tip2']=bags(O['S4-2-tip2'],[(342,790,24,19,20),(406,806,17,16,14)])
    for k in O: save(O[k],D+'out/'+k+'.png')
    sheet([O['S4-2-seated'],O['S4-2-tip1'],O['S4-2-seated'][860:1360,330:830]],'a2.png',1000)
