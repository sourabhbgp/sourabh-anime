import soundfile as sf, numpy as np, sys
from scipy import signal
SR=48000; T0=49.9
m=sf.read('audio-s4-s5/stems-S4S5v9/music.wav',dtype='float32',always_2d=True)[0].mean(1)
a,b=float(sys.argv[1]),float(sys.argv[2])
x=m[int((a-T0)*SR):int((b-T0)*SR)]
# spectral flux onset envelope, 10 ms hop
f,t,Z=signal.stft(x,SR,nperseg=2048,noverlap=2048-480); S=np.log1p(100*np.abs(Z))
fl=np.maximum(np.diff(S,axis=1),0).sum(0); fl=fl-fl.mean()
ac=np.correlate(fl,fl,'full')[len(fl)-1:]; ac/=ac[0]
lags=np.arange(len(ac))*0.01
for lo,hi in [(0.3,0.6),(0.6,1.0),(1.0,2.0)]:
    s=(lags>=lo)&(lags<hi); i=np.argmax(ac[s]); print(lo,hi,'peak lag',round(lags[s][i],3),round(ac[s][i],3))
pk=signal.find_peaks(fl,height=np.percentile(fl,90),distance=15)[0]
print('onsets',np.round(a+pk*0.01,2)[:40])
