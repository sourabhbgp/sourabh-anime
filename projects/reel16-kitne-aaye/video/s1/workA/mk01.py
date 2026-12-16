from layers_a import *
L={}; base=sage(ink(raw['S1-01'],Q01,B01,M01),SR['S1-01'],(1.20,1.17,1.60),True)
brow=[(290,280,215,135,-8),(780,260,160,150,10)]; mouth=[(575,935,250,232,-4)]; eyes=[(315,520,205,140,0),(800,505,125,140,0)]
put(base,reg('b1_BR','c01',brow,grow=9)); L['base']=base
for n in('b1_0','b1_M1','b1_M3','b1_M4'): L[n]=reg(n,'c01',mouth)
L['b1_EC']=reg('b1_EC','c01',eyes,grow=11)
L['p1_EC']=reg('p1_EC','c01p',[(330,815,120,60,4),(590,810,110,60,-4)],grow=3,feather=.7)
if os.path.exists('p1_JOY.png'): L['p1_JOY']=reg('p1_JOY','c01p',[(290,680,160,80,0),(590,660,170,90,0),(520,1130,230,90,-10)],grow=4,feather=.8)
# the sheet and the bare wood just round its edge, for the slide-in
p=cv2.dilate(M01[0],K(5)); H,W=p.shape; wood=raw['S1-01'].copy(); h=M01[1]
for y in range(1155,1462):
    xs=np.where(p[y])[0]
    if len(xs): R=xs.max()+2; r=np.arange(R-40,R); wood[y,r]=wood[y,np.minimum(2*R+2-r,W-1)]
for x in range(335,850):
    ys=np.where(p[1140:1300,x])[0]
    if len(ys): T=1140+ys.min()-2; c=np.arange(T,T+30); wood[c,x]=raw['S1-01'][2*T-4-c,x]
L['paper']=cv2.GaussianBlur(p.astype(np.float32),(0,0),.6); L['hand']=cv2.GaussianBlur(h.astype(np.float32),(0,0),.6); L['wood']=wood
cl=raw['S1-01']; plain=np.zeros_like(cl)
for y in range(1100,1300): yy=min(max(y,1170),1299); plain[y]=np.median(cl[yy,612:660],0)
near=((cv2.dilate(h,K(33))>0)&(poly([(326,1194),(354,1169),(640,1168),(640,1262),(293,1262)])>0)); blue=(cl[...,0]>cl[...,2]*1.08)&(cv2.dilate(h,K(5))==0); sheet=raw['S1-01'].copy(); zz=(near&(~blue|(h>0)))|((cv2.dilate(h,K(5))>0)&(p>0)); sheet[zz]=plain[zz]; L['sheet']=ink(sheet,Q01,B01,(M01[0],M01[1]*0))
ra=np.clip(cv2.GaussianBlur(cl,(0,0),.5)/np.maximum(plain,1),.5,1); sha=np.ones_like(cl); z=near&~blue&(h==0); sha[z]=ra[z]; L['sha']=cv2.GaussianBlur(sha,(0,0),.8)
pickle.dump(L,open('L01.pkl','wb'))
S='/private/tmp/claude-501/s/475202814710/scratchpad/'; c=lambda i:cv2.resize(i[400:840,250:690],(560,560))
o=[base]+[put(base.copy(),L[n]) for n in('b1_0','b1_M1','b1_M3','b1_M4','b1_EC')]; cv2.imwrite(S+'f01.png',np.vstack([np.hstack([c(i) for i in o[:3]]),np.hstack([c(i) for i in o[3:]])]))
