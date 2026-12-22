"""per-frame voice level and band balance of the lines of s4-r8 (scene frames), to place the mouths"""
import numpy as np, soundfile as sf, scipy.signal as ss
D='sound/s4-r8/stems/line-'
for n,a,b in (('m1',194,219),('breath-in',238,262),('breath-go',278,302),('m3',376,431),('m4',436,477),('m5',525,585)):
    x,sr=sf.read(D+n+'.wav'); x=x.mean(1) if x.ndim>1 else x; x=x/np.abs(x).max()
    B={k:ss.sosfiltfilt(ss.butter(4,v,'band',fs=sr,output='sos'),x) for k,v in dict(lo=(80,300),f1=(300,1000),f2=(1000,1800),f3=(1900,3200),s=(4500,10000)).items()}
    print('\n##',n,'frame sec level | lo f1 f2 f3 s')
    for f in range(a,b):
        i,j=int(f*sr/30),int((f+1)*sr/30); r=lambda y:20*np.log10(np.sqrt((y[i:j]**2).mean())+1e-6)
        print(f"{f} {f/30:5.2f} {r(x):4.0f} | "+' '.join(f'{r(B[k]):4.0f}' for k in B)+' '+'#'*int(max(0,r(x)+45)/2))
