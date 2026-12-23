"""Pitch (autocorrelation, 80-400 Hz) and loudness spread of voice files. usage: measure_voice.py <file>..."""
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
R=16000
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32)
def pitch(x):
    n=640;h=160;out=[];lev=[]
    for i in range(0,len(x)-n,h):
        f=x[i:i+n]*np.hanning(n); e=np.sqrt((f**2).mean()); lev.append(20*np.log10(e+1e-9))
        s=np.fft.irfft(np.abs(np.fft.rfft(f,2048))**2)
        w=np.fft.irfft(np.abs(np.fft.rfft(np.hanning(n),2048))**2); s=s/(w+1e-9)*w[0]/(s[0]+1e-12)
        a,b=R//400,R//80; top=s[a:b].max()
        # first strong local peak, not the global one: avoids octave-down errors
        k=next((j for j in range(a+1,b-1) if s[j]>=.88*top and s[j]>=s[j-1] and s[j]>=s[j+1]),a+int(s[a:b].argmax())); out.append((R/k,s[k]))
    lev=np.array(lev); gate=lev>lev.max()-30
    f0=np.array([o[0] for o in out]); q=np.array([o[1] for o in out])
    return f0[gate&(q>.6)],lev[gate]
def m(x):
    f,l=pitch(x)
    if len(f)<5: return "too short"
    return f"f0 med {np.median(f):.0f} Hz, spread p10-p90 {12*np.log2(np.percentile(f,90)/np.percentile(f,10)):.1f} st, level spread p10-p90 {np.percentile(l,90)-np.percentile(l,10):.1f} dB, {len(x)/R:.2f} s"
if __name__=="__main__":
    with ThreadPoolExecutor(6) as ex:
        for p,r in zip(sys.argv[1:],ex.map(lambda p:m(load(p)),sys.argv[1:])): print(p.split('/')[-1],r)
