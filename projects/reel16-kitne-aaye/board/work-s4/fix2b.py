# B6: S4-5 window a little earlier: half of the low gold back, leaves lifted. Panes only; bars, curtains, hair stay
def evening(a,core):
    H,W=a.shape[:2]; y=np.arange(H,dtype=np.float32); Y=[0,30,110,190,270,340,370,1672]; dl=lambda v:np.interp(y,Y,v)
    D3=np.stack([dl([0,0,8,20,34,47,48,48]),dl([0,0,4,12,21,28,28,28]),dl([0,0,0,0,1,1,-2,-2])],1)[:,None].astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]; v=a.mean(2); box=np.zeros((H,W),np.uint8); box[0:520,312:884]=1; (cx,cy,ax,ay)=core; hd=np.zeros((H,W),np.uint8); cv2.ellipse(hd,(cx,cy),(ax,ay),0,0,360,1,-1); box[hd>0]=0
    ok=box>0; sky=ok&(np.abs(r-g)<24)&(r-b<48)&(v>=106)&(v<195); bd=ok&~sky&(np.abs(r-g)<9)&(b>=r-1)&(v>=70)&(v<106); lf=ok&(v>38)&(v<82)&(g>=r-3)&(r-b<20)&(b<g+4)&~bd
    warm=np.clip(1-(r-b+2)/42,0,1)[...,None]   # what is already gold at the skyline gets less
    s=lambda m:cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((2,2),np.uint8)).astype(np.float32),(3,3),.6)[...,None]
    o=a+D3*s(sky)*warm; o=o+np.array([30,18,4],np.float32)*np.clip((y-150)/150,0,1)[:,None,None]*s(bd); k=(.55+.45*np.clip(y/330,0,1))[:,None,None]; o=o+a*(np.array([.36,.38,-.06],np.float32)*k)*s(lf); return np.clip(o,0,255)
c0=F('S4-5c'); d0=F('S4-5d'); e0=F('S4-5e')
R['S4-5c']=evening(c0,(617,455,97,100))
def onto(x0,x1):   # where a still was the base before, it is the new base now
    m=cv2.dilate((np.abs(x0-c0).max(2)>2).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32); return paste(R['S4-5c'],x1,m)
R['S4-5d']=onto(d0,d0)
# B10: under her hair the base's shoulder line runs on, the chain goes in under the hair, no loose tick
def neck(e):
    Z=8; x0,y0,w,h=640,600,60,50; p=cv2.resize(e[y0:y0+h,x0:x0+w],(w*Z,h*Z),interpolation=cv2.INTER_CUBIC); src=p.copy(); P=lambda L:(np.array([[(600+x/4.025-x0)*Z,(540+y/4.025-y0)*Z] for x,y in L])*16).astype(np.int32)
    skin=np.median(e[636:641,668:674].reshape(-1,3),0); wall=np.median(e[606:610,690:696].reshape(-1,3),0)
    k=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(k,[P([(232,262),(247,262),(247,300),(275,303),(312,322),(312,346),(238,346)])],1,cv2.LINE_AA,4); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),3)[...,None]; p=p*(1-k)+skin*k
    q=p.astype(np.float32).copy(); cv2.fillPoly(q,[P([(262,290),(330,290),(330,325),(305,316),(278,304)])],[float(v) for v in wall],cv2.LINE_AA,4)
    cv2.polylines(q,[P([(262,297),(280,305),(305,316),(322,323)])],False,(24.,18.,18.),12,cv2.LINE_AA,4); cv2.polylines(q,[P([(222,312),(228,292),(236,274),(250,256)])],False,(22.,18.,22.),19,cv2.LINE_AA,4)
    # her hair, whole, back on top: bun with one smooth lower edge
    hm=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(hm,[P([(244,200),(243,290),(247,309),(262,306),(288,300),(318,290),(345,272),(372,240),(420,200)])],1,cv2.LINE_AA,4); hm=cv2.GaussianBlur(hm.astype(np.float32),(0,0),2.5)[...,None]; q=q*(1-hm)+src*hm
    cv2.polylines(q,[P([(243,262),(243,290),(247,309),(262,306),(288,300)])],False,(20.,15.,16.),8,cv2.LINE_AA,4)
    o=e.copy(); n=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA); m=np.zeros((h,w),np.float32); m[3:-3,3:-3]=1; m=cv2.GaussianBlur(m,(0,0),1)[...,None]; o[y0:y0+h,x0:x0+w]=o[y0:y0+h,x0:x0+w]*(1-m)+n*m; return o
R['S4-5e']=onto(e0,evening(neck(e0),(605,460,97,100)))
g=lambda i,x,y,w,h,Z:cv2.resize(np.clip(i,0,255).astype(np.uint8)[y:y+h,x:x+w][...,::-1],(round(w*Z/h),Z),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(SP+'r2.png',cv2.hconcat([g(F('S4-4h'),0,0,941,800,760),g(c0,0,0,941,800,760),g(R['S4-5c'],0,0,941,800,760)])); cv2.imwrite(SP+'r3.png',cv2.hconcat([g(e0,600,540,160,160,760),g(R['S4-5e'],600,540,160,160,760),g(R['S4-5e'],300,250,560,480,760)]))
