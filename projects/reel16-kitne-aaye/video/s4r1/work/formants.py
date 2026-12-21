"""LPC formants of his lines, one row per frame: level, F1, F2, vowel guess"""
import numpy as np, scipy.io.wavfile as w, scipy.signal as ss, scipy.linalg as sl, warnings
warnings.filterwarnings('ignore')
for n,a,b in (('ask',9,115),('abhi',302,342),('tension',346,409)):
    sr,x=w.read(f'sound/s4/stems-r3/line-{n}.wav'); x=x.astype(float); x=x.mean(1) if x.ndim>1 else x; x/=np.abs(x).max()
    y=ss.resample_poly(x,11025,sr) if False else ss.resample(x[int(a/30*sr)-sr//5:int(b/30*sr)+sr//5],int(((b-a)/30+.4)*11000)); r=11000
    y=np.append(y[0],y[1:]-.95*y[:-1]); print('##',n)
    for f in range(a,b):
        c=int(((f+.5-a)/30+.2)*r); s=y[c-165:c+165]*np.hamming(330); ac=np.correlate(s,s,'full')[329:329+13]
        A=np.append(1,-sl.solve_toeplitz(ac[:12]+np.eye(12)[0]*1e-9*ac[0],ac[1:13])); R=np.roots(A); R=R[np.imag(R)>0]; fr=np.angle(R)*r/2/np.pi; bw=-np.log(np.abs(R))*r/np.pi
        F=sorted(v for v,q in zip(fr,bw) if v>180 and q<500)[:3]; lv=20*np.log10(np.sqrt((x[int(f*sr/30):int((f+1)*sr/30)]**2).mean())+1e-6)
        print(f, round(f/30,2), f'{lv:4.0f}', [int(v) for v in F])
