# check which s78n frame each FINAL5 tail frame shows (offset search)
import subprocess, numpy as np
W,H=1080,1920
def dec(path, start, n, scale=8):
    p=subprocess.run(['ffmpeg','-v','error','-ss','%.4f'%(start/30),'-i',path,'-frames:v',str(n),'-vf','scale=%d:%d'%(W//scale,H//scale),'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H//scale,W//scale).astype(float)
a=dec('render/film-FINAL5.mp4',4600,379)
b=dec('render/s78n-F.mp4',1000,410)
for i in (0,50,100,200,300,378):
    d=[np.abs(a[i]-b[j]).mean() for j in range(len(b))]
    j=int(np.argmin(d)); print('F5',4600+i,'-> s78n',1000+j,'diff %.2f'%d[j], 'offset',4600+i-1000-j)
