"""Scene 4 r6: his look up AT her. 3u = S4-3q without the water, the irises reaching the lower lid (no white under them), thin lids; 3v = the same with 3n's parted lips. All else is 3q. Writes video/s4r6/work/mid/."""
import sys; sys.path.insert(0,'video/s4r5/work'); from lids3 import *
O='video/s4r6/work/mid/'; q=cv2.imread('board/frames/S4-3q.png').astype(np.float32); ink=np.float32([10,10,11]); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
col=lambda x,y:np.median(q[y-5:y+5,x-5:x+5].reshape(-1,3),0)
#  white fill over the water             lid line p0 c p1            iris: x, half width, y that stays, stretch, end   colours at
E=[([(652,884),(700,908),(745,924),(785,927),(822,922),(819,944),(780,942),(720,932),(680,916),(658,896)],((655,886),(712,929),(821,938)),(783,56,853,1.09,975),(690,885),(905,1000),[(828,944),(824,954),(780,956),(720,948),(672,928),(650,906)]),
   ([(1008,994),(1050,1014),(1088,1024),(1125,1022),(1146,1014),(1142,1036),(1110,1042),(1050,1030),(1006,1004)],((1004,1003),(1076,1043),(1143,1030)),(1089,55,945,1.09,1070),(1018,975),(905,1000),[(1150,1034),(1148,1050),(1120,1060),(1084,1057),(1050,1045),(1003,1018)])]
C=[(col(*e[3]),col(*e[4])) for e in E]
for (sc,ln,(cx,hw,y0,k,y1),_,_,low),(wh,sn) in zip(E,C):
    q0=q; m=area(sc,.8); q=q*(1-m)+wh*m
    a=np.clip((hw+10-np.abs(xx-cx))/10,0,1); d=np.where((yy>y0)&(yy<y1),(yy-y0)*(1-1/k),0)*a; q=cv2.remap(q,xx,yy-d.astype(np.float32),cv2.INTER_CUBIC)
    c,l=lash(*ln,2.5,6,2.5); under=area(np.vstack([c,[(c[-1,0]+4,c[-1,1]+3),(c[-1,0]+34,c[-1,1]+6),(c[-1,0]+34,c[-1,1]+60),(c[0,0]-34,c[0,1]+90),(c[0,0]-34,c[0,1]+8)]]),.8); q=q*(1-under)+q0*under      # below the lid 3q's own skin
    m=area(np.vstack([c,np.float32(low)]),.8); q=q*(1-m)+sn*m; m=area(l,.5); q=q*(1-m)+ink*m
u=q.round().clip(0,255).astype(np.uint8); cv2.imwrite(O+'3u.png',u)
n=cv2.imread('board/frames/S4-3n.png').astype(np.float32); m=np.zeros((H,W),np.float32); m[int(.363*H):int(.41*H),int(.375*W):int(.50*W)]=1; m=cv2.GaussianBlur(m,(0,0),2)[...,None]
cv2.imwrite(O+'3v.png',(u*(1-m)+n*m).round().clip(0,255).astype(np.uint8))
