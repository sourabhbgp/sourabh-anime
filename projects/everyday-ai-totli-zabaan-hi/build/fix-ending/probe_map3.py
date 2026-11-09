import subprocess, numpy as np, sys
W,H=1080,1920
def dec(path, sel0, n, s=4):
    p=subprocess.run(['ffmpeg','-v','error','-i',path,'-vf','select=gte(n\\,%d),scale=%d:%d'%(sel0,W//s,H//s),'-vsync','0','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H//s,W//s,3).astype(float)
a=dec('render/film-FINAL5.mp4',4640,339)   # 4640..4978
b=dec('render/s78n-F.mp4',1060,350)        # 1060..1409
c=dec('render/film-FINAL3.mp4',4640+274,339)
print('F5 vs F3 same index: max mean diff', max(np.abs(a[i]-c[i]).mean() for i in range(len(a))))
for i in range(0,339,20):
    d=[np.abs(a[i]-b[j]).mean() for j in range(len(b))]; j=int(np.argmin(d)); print(4640+i, 1060+j, '%.2f'%d[j], 'at 3569: %.2f'%np.abs(a[i]-b[4640+i-3569-1060]).mean())
