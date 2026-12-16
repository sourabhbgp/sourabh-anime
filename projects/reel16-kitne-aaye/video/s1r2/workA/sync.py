"""mouth strip of a shot against the voice level: sync.py 01|02|03 x y X Y from to"""
import cv2,numpy as np,subprocess,sys
S='/private/tmp/claude-501/s/438157822115/scratchpad/'; s=sys.argv[1]; x,y,X,Y,a,b=map(int,sys.argv[2:8]); O={'00':120,'01':190,'02':238,'03':310}[s]
lv={}
for n in('voice','laugh','breath'):
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../../../sound/s1/stems-r2/{n}.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); lv[n]=[20*np.log10(np.sqrt((v[i*1600:(i+1)*1600]**2).mean())+1e-6) for i in range(790)]
c=cv2.VideoCapture(f'../shots/S1-{s}.mp4'); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
T=[]
for f in range(a,b):
    t=cv2.resize(F[f-O][y:Y,x:X],(150,150*(Y-y)//(X-x)),interpolation=cv2.INTER_AREA); bar=np.zeros((44,150,3),np.uint8)
    for k,(n,col) in enumerate((('voice',(0,200,0)),('laugh',(0,160,255)),('breath',(255,160,0)))): L=lv[n][f-120]; cv2.rectangle(bar,(0,k*9),(int(150*np.clip((L+50)/40,0,1)),k*9+7),col if L>-32 else (60,60,60),-1)
    cv2.putText(bar,str(f),(2,42),0,.42,(255,255,255),1); T.append(np.vstack([t,bar]))
while len(T)%16: T.append(T[0]*0)
cv2.imwrite(S+f'y{s}.png',np.vstack([np.hstack(T[i:i+16]) for i in range(0,len(T),16)]))
