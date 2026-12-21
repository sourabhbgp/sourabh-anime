import sys; sys.path.insert(0, "../s3"); import os; D=os.getcwd()
from lib_r3 import *
from scipy.signal import stft
os.chdir(D)
for a,b in ((62.5,65),(66.3,70),(77.6,80)):
    x = piano(a-.5, b-a+1).mean(1); f,t,Z = stft(x, SR, nperseg=2048, noverlap=2048-240); M=np.log1p(200*abs(Z)); o=np.maximum(np.diff(M,axis=1),0).sum(0); t=t[1:]+a-.5; k=[i for i in range(12,len(o)-12) if o[i]==o[i-12:i+13].max() and o[i]>np.median(o)*2.0 and a<=t[i]<=b]
    e=lambda s: 20*np.log10(np.sqrt((x[int((s-a+.5)*SR):int((s-a+.6)*SR)]**2).mean())+1e-9)
    print(a,b," ".join("%.2f(%.0f)"%(t[i],o[i]/np.median(o)*10) for i in k)); print("  level/0.1:", " ".join("%.1f:%.0f"%(s,e(s)) for s in np.arange(a,b,.1)))
