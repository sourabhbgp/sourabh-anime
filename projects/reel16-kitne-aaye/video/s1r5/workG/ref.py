import sys; sys.path.insert(0,'video/s1r5/workG'); from final import *
import subprocess
a=cv2.imread(G+'out/f119.png').astype(float); h=np.clip(HK.frame(119),0,255)
FL='flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp'
q=subprocess.run(['ffmpeg','-v','error','-i','video/s1r2/hook-plus-s1-r4.mp4','-vf',f"select='between(n,117,119)',scale=in_color_matrix=bt709:in_range=tv:out_range=pc:{FL},format=bgr24",'-vsync','0','-f','rawvideo','-'],capture_output=True).stdout
v=np.frombuffer(q,np.uint8).reshape(-1,1920,1080,3).astype(float); np.save(G+'out/r4ref.npy',v.astype(np.uint8))
print('hook code vs film',(h-v[2]).reshape(-1,3).mean(0),abs(h-v[2]).mean()); print('mine vs hook code',(a-h).reshape(-1,3).mean(0),abs(a-h).mean()); print('mine vs film',abs(a-v[2]).mean(),'film 118-119',abs(v[2]-v[1]).mean(),'117-118',abs(v[1]-v[0]).mean())
d=abs(a-h).mean(2); print('rows',[round(d[i:i+120].mean(),2) for i in range(0,1920,120)]); cv2.imwrite(G+'out/d119.png',np.clip(d*6,0,255)[::2,::2])
