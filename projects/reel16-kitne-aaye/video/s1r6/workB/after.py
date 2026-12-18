"""Checks on the finished r6 files and strip-B.jpg. after.py <scratch folder>"""
import subprocess,cv2,numpy as np,sys; T=sys.argv[1]+'/'
def rd(p,h=1920):
    w=h*9//16; q=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={w}:{h}:in_color_matrix=bt709:in_range=tv:out_range=pc:flags=area,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout; return np.frombuffer(q,np.uint8).reshape(-1,h,w,3)
V={}; J=[('S1-04-r6',471),('S1-05-r6',543),('S1-05h-r6',592),('S1-07-r6',763)]
for n,a in J:
    v=rd(f'video/s1r6/{n}.mp4',960); print(n,len(v),'film',a,'to',a+len(v)-1); V.update({(n,a+i):v[i] for i in range(len(v))})
    d=[np.abs(v[i].astype(int)-v[i-1]) for i in range(1,len(v))]; m=[float(x.mean()) for x in d]; print('  smallest change %.3f at %d; over 1.5:'%(min(m),a+1+int(np.argmin(m))),[(a+1+i,round(x,1)) for i,x in enumerate(m) if x>1.5])
# 07: the boy must be r5's (= r2 file)
A,B=rd('video/s1r6/S1-07-r6.mp4',960),rd('video/s1r2/shots/S1-07.mp4',960); d=np.abs(A.astype(int)-B).max(3); col=d.max(0); ys,xs=np.where(col>14); print('07 changed area, x %d-%d y %d-%d of 540x960'%(xs.min(),xs.max(),ys.min(),ys.max())); print('07 lower right (boy) x>330,y>560: biggest',d[:,560:,330:].max(),'face box mean %.3f'%d[:,560:800,360:520].mean())
cv2.imwrite(T+'d07.png',(np.clip(col*6,0,255)).astype(np.uint8))
def lab(i,t): i=i.copy(); cv2.putText(i,t,(6,20),0,.55,(0,0,0),4,cv2.LINE_AA); cv2.putText(i,t,(6,20),0,.55,(255,255,255),1,cv2.LINE_AA); return i
def sheet(L,n,h,p,q=90):
    I=[lab(cv2.resize(V[k],(h*9//16,h),interpolation=cv2.INTER_AREA),str(k[1])) for k in L]; I+=[I[0]*0+255]*(-len(I)%n); cv2.imwrite(p,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,q])
k=lambda n,fs:[(n,f) for f in fs]
S=k('S1-04-r6',[471,475,478,481,483,511,514,516,518,520,522,525,533,535,537])+k('S1-05-r6',[543,545,547,549,551,554,556,562,564,566,568,570,572,591])+k('S1-05h-r6',[592,598,601,604,612,633,639,660])+k('S1-07-r6',[771,775,779,782,786,791,795,799,842,846,849,852,855,858,862,880])
sheet(S,9,480,'video/s1r6/strip-B.jpg'); sheet(k('S1-04-r6',range(508,543,2))+k('S1-05-r6',range(543,592,2))+k('S1-05h-r6',range(592,614,2)),11,360,T+'run.png')
sheet([('S1-04-r6',542),('S1-05-r6',543),('S1-05-r6',591),('S1-05h-r6',592),('S1-05h-r6',668),('S1-07-r6',771),('S1-07-r6',893)],7,640,T+'cuts.png')
