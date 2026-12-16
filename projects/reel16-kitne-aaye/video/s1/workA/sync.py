import cv2,numpy as np,subprocess,sys
P='/private/tmp/claude-501/s/475202814710/scratchpad/'
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../../sound/s1/stems/voice.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); lv=[20*np.log10(np.sqrt((v[i*1600:(i+1)*1600]**2).mean())+1e-6) for i in range(485)]
J={'05':(243,298,1,(490,400,640,550)),'06':(328,346,1,(480,540,590,650)),'07':(392,464,1,(640,1230,840,1430))}
c=cv2.VideoCapture('s1-r1.mp4'); F=[c.read()[1] for _ in range(480)]
for n,(a,b,s,(x,y,X,Y)) in J.items():
    T=[]
    for f in range(a,b,s):
        z=140 if n!='05eye' else 300; t=cv2.resize(F[f][y:Y,x:X],(z,z),interpolation=cv2.INTER_AREA); bar=np.zeros((34,z,3),np.uint8); L=lv[f]; cv2.rectangle(bar,(0,0),(int(z*np.clip((L+50)/40,0,1)),12),(0,200,0) if L>-30 else (0,0,160),-1); cv2.putText(bar,str(f),(2,31),0,.45,(255,255,255),1); T.append(np.vstack([t,bar]))
    k=18 if n!='05eye' else 8
    while len(T)%k: T.append(T[0]*0)
    cv2.imwrite(P+f'y{n}.png',np.vstack([np.hstack(T[i:i+k]) for i in range(0,len(T),k)]))
