"""raw Y U V of the joined file against its sources (mean change)"""
import numpy as np,subprocess
k=1080*1920
def ff(p,n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'select=eq(n\\,{n})','-vsync','0','-f','rawvideo','-pix_fmt','yuv420p','-'],capture_output=True).stdout,np.uint8).astype(int)
for src,n,m in(('../hook/hook-r1.mp4',0,0),('../hook/hook-r1.mp4',119,119),('shots/S1-00.mp4',40,160),('shots/S1-03.mp4',90,400),('shots/S1-05.mp4',8,537),('shots/S1-05h.mp4',0,586),('shots/S1-07.mp4',60,817)):
    a=ff(src,n)
    for f,o in(('hook-plus-s1-r2.mp4',m),('s1-r2.mp4',m-120)):
        if o<0: continue
        b=ff(f,o); print(src.split('/')[-1],'film frame',m,f,'Y U V',[round(float((b[s]-a[s]).mean()),2) for s in(slice(0,k),slice(k,k*5//4),slice(k*5//4,None))],'abs Y',round(np.abs(a[:k]-b[:k]).mean(),2))
