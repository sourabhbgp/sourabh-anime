"""mouth strips from the JOINED file against the round 3 stems: sync2.py file out.png  x y X Y from to step  [x y X Y from to step ...]"""
import cv2,numpy as np,subprocess,sys
R='../../sound/s1/'; A=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
db=lambda v,n:np.array([20*np.log10(np.sqrt((v[i*1600:(i+1)*1600]**2).mean())+1e-6) if len(v)>=(i+1)*1600 else -120 for i in range(n)])
lv={n:db(A(R+f'stems-r2/{n}.wav'),768) for n in('voice','laugh','breath')}; l3=db(A(R+'stems-r3/last-1.wav'),768); lv['voice'][645:]=l3[645:]; lv['breath'][645:]=-120   # round 3 changed only 25.50 to 28.46
a,b=A(sys.argv[1]),A(R+'hook-plus-s1-r3.wav'); m=min(len(a),len(b)); n=2**21; c=np.fft.irfft(np.fft.rfft(a[:m],n)*np.conj(np.fft.rfft(b[:m],n))); k=int(c.argmax()); print('sound offset in the file, samples:',k if k<n//2 else k-n)
v=lv['voice']>-34; e=np.diff(np.r_[0,v.astype(int),0]); print('voice parts (film frames):',[(int(i)+120,int(j)+120) for i,j in zip(np.where(e>0)[0],np.where(e<0)[0]) if j-i>2])
cap=cv2.VideoCapture(sys.argv[1]); F=[]
while 1:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
q=list(map(int,sys.argv[3:])); rows=[]
for g in range(0,len(q),7):
    x,y,X,Y,s,t,st=q[g:g+7]; T=[]
    for f in range(s,t,st):
        i=cv2.resize(F[f][y:Y,x:X],(130,110),interpolation=cv2.INTER_AREA); bar=np.zeros((42,130,3),np.uint8)
        for k,(n,col) in enumerate((('voice',(0,200,0)),('laugh',(0,160,255)),('breath',(255,160,0)))): L=lv[n][f-120]; cv2.rectangle(bar,(0,k*8),(int(130*np.clip((L+50)/40,0,1)),k*8+6),col if L>-34 else (60,60,60),-1)
        cv2.putText(bar,str(f),(2,40),0,.42,(255,255,255),1); T.append(np.vstack([i,bar]))
    while len(T)%18: T.append(T[0]*0)
    rows+=[np.hstack(T[i:i+18]) for i in range(0,len(T),18)]
cv2.imwrite(sys.argv[2],np.vstack(rows))
