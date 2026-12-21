"""Round 3 = build_r2.py; only the skin of his feet loses its blood, like his face before and after (247,183,135 > about 214,176,146). frames CACHE a b | encode CACHE OUT"""
import sys,os; sys.path.insert(0,'video/s6floor/work'); import build_r2 as Q,cv2,numpy as np
GAIN=np.float32([146/135,176/183,214/247])                        # BGR
def pale(im):
    f=im.astype(np.float32); c=(f[...,2]-f[...,0])/np.maximum(f[...,2],1); core=((f[...,2]-f[...,0]>60)&(f[...,2]>120)).astype(np.uint8); core[:1100]=0; core[1800:]=0; core[:,900:]=0
    a=np.clip((c-.29)/.08,0,1)*(f[...,2]>30)*cv2.dilate(core,np.ones((7,7),np.uint8)); return np.clip(f*(1+(GAIN-1)*a[...,None]),0,255).round().astype(np.uint8)
class Set3(Q.Set2):
    def __init__(s): super().__init__(); s.b=pale(s.b); s.u=pale(s.u)
if __name__=='__main__':
    C=sys.argv[2]
    if sys.argv[1]=='encode': import subprocess; subprocess.run([sys.executable,'video/s6floor/work/build.py','encode',C,sys.argv[3]],check=True); sys.exit()
    os.makedirs(C,exist_ok=True); s=Set3()
    for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',Q.frame(s,f),[cv2.IMWRITE_PNG_COMPRESSION,1])
