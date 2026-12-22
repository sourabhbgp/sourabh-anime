import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
SR=48000; w=sf.read("stems/fx-washing-up.wav")[0].mean(1); y=sf.read("s5-r4.wav")[0].mean(1)-w; p=butter(4,[350,6000],"band",fs=SR,output="sos"); d=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
for n,f in (("full",lambda x:x),("phone",lambda x:sosfiltfilt(p,x))):
    a,b=f(w),f(y); print(n," ".join("%.2f:%+.0f"%(t,d(a[int(t*SR):int((t+.05)*SR)])-d(b[int(t*SR):int((t+.05)*SR)])) for t in list(np.arange(.9,2.45,.05))+list(np.arange(5.4,6.3,.05))))
