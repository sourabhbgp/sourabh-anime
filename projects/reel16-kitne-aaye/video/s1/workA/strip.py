import cv2,numpy as np,subprocess
P='/private/tmp/claude-501/s/475202814710/scratchpad/'
c=cv2.VideoCapture('s1-r1.mp4'); F=[c.read()[1] for _ in range(480)]
fs=[0,5,19,34,45,52,76,93,116,130,142,148,165,183,192,203,229,247,272,290,306,345,404,470]; T=[]
for f in fs: t=cv2.resize(F[f],(270,480),interpolation=cv2.INTER_AREA); cv2.rectangle(t,(0,0),(86,26),(0,0,0),-1); cv2.putText(t,f'{f/30:.2f}s',(5,19),0,.55,(255,255,255),1,cv2.LINE_AA); T.append(t)
cv2.imwrite('strip-r1.jpg',np.vstack([np.hstack(T[i:i+8]) for i in(0,8,16)]),[cv2.IMWRITE_JPEG_QUALITY,90])
cv2.imwrite(P+'end.png',np.hstack([cv2.resize(F[f][1050:1650,440:1080],(512,480)) for f in(404,438,455,466,479)]))
h=cv2.VideoCapture('hook-plus-s1-r1.mp4'); H=[h.read()[1] for _ in range(630)]; k=cv2.VideoCapture('../hook/hook-r1.mp4'); K=[k.read()[1] for _ in range(150)]
print('hook diff mean',max(np.abs(H[i].astype(int)-K[i]).mean() for i in range(0,150,7)).round(2),'scene diff',max(np.abs(H[150+i].astype(int)-F[i]).mean() for i in range(0,480,17)).round(2)); cv2.imwrite(P+'hk.png',np.hstack([cv2.resize(H[f],(270,480),interpolation=cv2.INTER_AREA) for f in(0,54,60,119,120,149,150,151,155)]))
r=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
w=r('../../sound/s1/s1-r1.wav'); hw=r('../../sound/hook/hook-C.wav')
for n,a,b,o in(('s1',r('s1-r1.mp4'),w,0),('hook+s1 scene part',r('hook-plus-s1-r1.mp4'),w,240000),('hook+s1 hook part',r('hook-plus-s1-r1.mp4'),hw,0)):
    L=min(len(b),480000,len(a)-o)-4000; x=a[o:o+L].astype(float); y=b[:L].astype(float); n_=2**20; k_=np.fft.irfft(np.fft.rfft(x,n_)*np.conj(np.fft.rfft(y,n_))); i=k_.argmax(); i=i-n_ if i>n_//2 else i; print(n,'offset samples',i,'corr',np.corrcoef(x[2000:],y[2000:])[0,1].round(4))
