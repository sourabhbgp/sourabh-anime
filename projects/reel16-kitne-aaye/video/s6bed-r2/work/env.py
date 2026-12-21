"""env.py: level (dB) and brightness per film frame of one voice stem"""
import subprocess,sys,numpy as np
def env(p,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32); h=1600; o=[]
    for f in range(round(a*30),round(b*30)):
        s=x[f*h:(f+1)*h]; e=20*np.log10(np.sqrt((s**2).mean())+1e-6); q=np.abs(np.fft.rfft(s*np.hanning(h))); F=np.fft.rfftfreq(h,1/48000); o.append((f,round(e),int((q*F).sum()/(q.sum()+1e-9))//100,round(float(q[(F>450)&(F<1100)].sum()/(q[(F>100)&(F<4000)].sum()+1e-9)),2)))
    return o
if __name__=='__main__':
    for n,a,b in(('kisne',1.0,2.6),('khud-diya',2.8,4.4),('khud',4.8,5.4),('exam',6.8,8.1),('subah',8.3,9.5)): print(n,' '.join(f'{f}:{e}/{c}/{l}' for f,e,c,l in env(f'sound/s6/stems-r4/line-{n}.wav',a,b)))
