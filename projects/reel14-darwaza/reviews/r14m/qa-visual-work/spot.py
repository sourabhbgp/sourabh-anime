import subprocess, numpy as np, sys
from PIL import Image
M='video/r14m/darwaza-r14m.mp4'; L='video/r14/darwaza-r14l.mp4'
def grab(v,n,out):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(n/30),'-i',v,'-frames:v','1',out],check=True)
    return np.asarray(Image.open(out).convert('RGB')).astype(int)
for n in [1132, 1720, 287, 905, 2050, 3080, 3990]:
    ln = n if n < 1708-12+12 and n<1696 else n+12
    if n==1132: ln=1132
    a=grab(M,n,f'{sys.argv[1]}/m{n}.png'); b=grab(L,ln,f'{sys.argv[1]}/l{ln}.png')
    d=np.abs(a-b); print(n, ln, 'mean', round(d.mean(),3), 'max', d.max())
