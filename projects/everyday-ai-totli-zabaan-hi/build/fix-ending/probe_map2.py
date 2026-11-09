import subprocess, numpy as np
W,H=1080,1920
def dec(path, start, n, scale=4, fmt='rgb24'):
    p=subprocess.run(['ffmpeg','-v','error','-ss','%.4f'%(start/30),'-i',path,'-frames:v',str(n),'-vf','scale=%d:%d'%(W//scale,H//scale),'-f','rawvideo','-pix_fmt',fmt,'-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H//scale,W//scale,3).astype(float)
a=dec('render/film-FINAL5.mp4',4700,3); b=dec('render/film-FINAL3.mp4',4700+5253-4979,3); c=dec('render/s78n-F.mp4',1131,3); d=dec('render/film-FINAL4-v.mp4',4700+5153-4979,3)
print('F5-F3',np.abs(a-b).mean(),'F5-F4v',np.abs(a-d).mean(),'F5-s78',np.abs(a-c).mean(), 'mean F5 vs s78 per chan',a.mean((0,1,2)),c.mean((0,1,2)))
