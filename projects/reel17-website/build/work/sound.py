import subprocess,numpy as np
r=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-map','0:a','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
w=r('../audio/reel17-audio-r2.wav')
for f in ('reel17-v3.mp4','reel17-v3-post.mp4','reel17-v3-nowatermark.mp4'):
    a=r(f); n=min(len(a),len(w)); e=a[:n]-w[:n]; print(f,'samples',len(a),'wav',len(w),'| difference',round(20*np.log10(np.sqrt((e**2).mean())/np.sqrt((w[:n]**2).mean())),1),'dB under the sound | corr at 0:',round(float(np.corrcoef(a[:n,0],w[:n,0])[0,1]),6),'at +-1:',[round(float(np.corrcoef(a[1:n,0],w[:n-1,0])[0,1]),4),round(float(np.corrcoef(a[:n-1,0],w[1:n,0])[0,1]),4)])
