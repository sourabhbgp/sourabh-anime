"""All round 2 stills from the locked layers -> video/s1/workR2/final/*.png (then copied into board/frames by hand). Run from projects/reel16-kitne-aaye."""
import sys; sys.path[:0]=['video/s1/workR2','board/preview']
import cv2,numpy as np,pickle,os,build_s1 as P; from faces import *; from PIL import Image
D=W+'final/'; os.makedirs(D,exist_ok=True); S='/private/tmp/claude-501/s/891374620254/scratchpad/'; F=lambda n:rd(f'board/frames/{n}.png')
st=states(); base={n:pickle.load(open(f'video/s1/workA/L{n}.pkl','rb')) for n in('01','02','03')}
def part(name,key,ell): return reg(name,key,ell)
def save(n,i): cv2.imwrite(D+n+'.png',i.clip(0,255).round().astype(np.uint8)); return i
I={}
I['S1-00']=save('S1-00',rd(W+'out/00-fix.png')); I['S1-00b']=save('S1-00b',rd(W+'out/S1-00b.png'))
b3=base['03']['base'].astype(np.float32); I['03 hurt']=b3; I['03 grin']=put(b3,base['03']['b3_A'])
calm=put(b3,base['03']['pa_T2'],base['03']['mu_T2'])   # by 14.20 the laugh is over: closed happy mouths
I['S1-03b']=save('S1-03b',put(calm,st['03_mouth'],st['03_eyes_up'])); I['03 smile down']=put(calm,st['03_mouth'])
I['S1-04b']=save('S1-04b',put(F('S1-04'),st['04_F1'])); I['04 bat']=put(F('S1-04'),st['04_F2'])
h=rd(W+'out/05-hands.png'); w=h[1000:1055,838:846].mean(1); h[1000:1055,826:835]=h[1000:1055,826:835]*0+w[:,None]   # thin blue sliver beside the table
I['S1-05b']=save('S1-05b',put(h,st['05_F1'])); I['05 at bat']=put(h,st['05_E0']); I['05 up']=put(F('S1-05'),st['05_F1'])
A=rd(W+'out/05h-A4.png'); Bq=rd(W+'out/05h-B1.png'); z=cv2.fillPoly(np.zeros(A.shape[:2],np.uint8),[np.array([(150,470),(941,470),(941,1110),(150,1110)],np.int32)],1); m=cv2.GaussianBlur(z.astype(np.float32),(0,0),2)[:,:,None]
I['S1-05h']=save('S1-05h',A); I['S1-05h2']=save('S1-05h2',A*(1-m)+Bq*m)
f7=F('S1-07'); I['07 old']=f7; eb=part('07-L','07',E07+BR07); I['S1-07a']=save('S1-07a',put(f7,eb)); I['07 L']=put(f7,st['07_L']); ml=part('07-L2','07',E07+BR07+M07); ml['m'][:int(890*330/1254)]=0; I['07 L2']=put(f7,eb,ml); I['S1-07b']=save('S1-07b',I['07 L2'])
st['07_speak_eyes']=eb; st['07_last_mouth']=ml; pickle.dump(st,open(W+'layers.pkl','wb'))
pickle.dump({k:v.clip(0,255).astype(np.uint8) for k,v in I.items()},open(W+'stills.pkl','wb'))
c=lambda i,k:cv2.resize(i[B[k][1][1]:B[k][1][3],B[k][1][0]:B[k][1][2]],(460,460),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(S+'n.png',np.vstack([np.hstack([c(I[k],'07') for k in('07 old','S1-07a','07 L','07 L2')]),np.hstack([np.vstack([cv2.resize(I[k],(360,640),interpolation=3)[290:] ,np.zeros((110,360,3))]) for k in('07 old','S1-07a','07 L','07 L2')]+[np.zeros((460,400,3))])]).clip(0,255))

# preview: text on the bare wood, the red 82 on the sheet, the whole scene in film order
from PIL import ImageDraw,ImageFont
pil=lambda i:Image.fromarray(i.clip(0,255).astype(np.uint8)[:,:,::-1]); bgr=lambda q:np.asarray(q)[:,:,::-1].astype(np.float32)
def ink(i,Q,box):
    k=3; u0,v0,u1,v1=box; q=[P.lerp(Q,u0,v0),P.lerp(Q,u1,v0),P.lerp(Q,u1,v1),P.lerp(Q,u0,v1)]; l=P.warp(P.mark(),[(x*k,y*k) for x,y in q],(941*k,1672*k)); l=cv2.resize(np.asarray(l),(941,1672),interpolation=cv2.INTER_AREA).astype(np.float32)/255; ys,xs=np.where(l>.3); print('82: centre %.1f %% across, %.1f %% down; from %.1f to %.1f %%'%(100*(xs.min()+xs.max())/2/941,100*(ys.min()+ys.max())/2/1672,100*ys.min()/1672,100*ys.max()/1672)); return i*(1-l[:,:,None]*(1-np.array([38,30,214],np.float32)/255))
Q00=[(232,905),(782,905),(868,1494),(149,1496)]; B00=(.44,.03,.98,.455); p82=ink(I['S1-00b'],Q00,B00); cv2.imwrite('board/preview/S1-00b.png',p82)
t=pil(I['S1-00']); ImageDraw.Draw(t).text((470.5,1003),'100 din pehle',font=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',80,index=2),fill=(255,255,255),anchor='mm'); t=bgr(t); cv2.imwrite('board/preview/S1-00.png',t)
R=[('4.50',t,'Same table, 100 days earlier'),('6.10',p82,'"Papa!" His paper: 82'),('6.60',base['01']['base'],'His big happy face. He waits'),('8.20',base['02']['base'],'Papa is proud, then jokes'),('10.60',I['03 grin'],'Baaki eighteen kahan gaye?'),('12.20',I['03 hurt'],'The smile stops. Nobody sees'),('14.20',I['S1-03b'],'A small smile, for them'),
('15.50',I['S1-04b'],'Ek over! Glad of her, still hurt'),('17.90',I['S1-05b'],'Papa lovingly takes the bat'),('20.80',I['S1-05h'],'Haan? His hands are empty'),('21.50',I['S1-05h2'],'They close on nothing'),('22.10',F('S1-06'),'Sau din hi toh hain'),('26.95',I['S1-07a'],'Kisi ko dena mat. Smiles for Papa'),('28.95',I['S1-07b'],'Papa cannot see. The smile goes')]
w,h=360,640; n=7; G=Image.new('RGB',(20+n*(w+20),2*(h+110)+20),(24,24,27)); d=ImageDraw.Draw(G); f1=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',28,index=0); f2=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',22,index=5)
for k,(a,i,l) in enumerate(R):
    x,y=20+k%n*(w+20),20+k//n*(h+110); d.text((x,y),a+' s',font=f1,fill=(255,200,90)); d.text((x,y+38),l,font=f2,fill=(240,240,240)); G.paste(pil(np.asarray(i,np.float32)).resize((w,h),Image.LANCZOS),(x,y+76))
G.save('board/preview/s1-r2-sheet.png'); print(G.size)
X=[('03','S1-03b'),('03','03 smile down'),('04','S1-04b'),('04','04 bat'),('05','S1-05b'),('05','05 at bat'),('07','S1-07a'),('07','S1-07b')]
cv2.imwrite(S+'q.png',np.vstack([np.hstack([c(I[k],b) for b,k in X[i:i+4]]) for i in(0,4)]).clip(0,255))
