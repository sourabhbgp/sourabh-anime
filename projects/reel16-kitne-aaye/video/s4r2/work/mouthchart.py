"""per-frame voice level and band balance of his lines (scene frames), to place the mouths"""
import numpy as np, scipy.io.wavfile as w, scipy.signal as ss
D='sound/s4/stems-r3/line-'
for n,a,b in (('ask',8,118),('abhi',300,345),('tension',344,412),('aao',114,152),('breath-in',224,244)):
    sr,x=w.read(D+n+'.wav'); x=x.astype(float); x=x.mean(1) if x.ndim>1 else x; x/=np.abs(x).max()
    B={k:ss.sosfiltfilt(ss.butter(4,v,'band',fs=sr,output='sos'),x) for k,v in dict(f1=(250,1000),f2=(1000,1800),f3=(1900,3200),s=(4500,10000)).items()}
    print('\n##',n,len(x)/sr)
    row=[]
    for f in range(a,b):
        i,j=int(f*sr/30),int((f+1)*sr/30); r=lambda y:20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-6)
        row.append(f"{f} {f/30:5.2f} {r(x):4.0f} | {r(B['f1']):4.0f} {r(B['f2']):4.0f} {r(B['f3']):4.0f} {r(B['s']):4.0f} "+'#'*int(max(0,r(x)+45)/2))
    print('\n'.join(row))
