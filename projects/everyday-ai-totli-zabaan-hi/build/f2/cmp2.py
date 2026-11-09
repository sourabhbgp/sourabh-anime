import subprocess, numpy as np, cv2
i=776
b=subprocess.run(['ffmpeg','-v','error','-i','render/s78n-F.mp4','-vf',f'select=eq(n\\,{i}),scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=bgr24','-frames:v','1','-f','rawvideo','-'],capture_output=True).stdout
o=np.frombuffer(b,np.uint8).reshape(1920,1080,3).astype(np.float32); n=cv2.imread('build/s78n2/f%04d.png'%i).astype(np.float32)
d=n-o; print(d.reshape(-1,3).mean(0), np.abs(d).mean())
g=lambda a: cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); print(cv2.phaseCorrelate(g(o),g(n)))
for c in range(3):
    x=n[...,c].ravel(); y=o[...,c].ravel(); A=np.vstack([x,np.ones_like(x)]).T; print(np.linalg.lstsq(A,y,rcond=None)[0])
