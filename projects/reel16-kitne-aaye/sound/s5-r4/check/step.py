import numpy as np, soundfile as sf, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
SR=48000; x=np.vstack([sf.read("stems/music.wav")[0][-2*SR:],sf.read("../s6-r7/stems/music.wav")[0][:10*SR]]).mean(1); d=lambda y:20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
print("piano 1 s levels from 2 s before the cut:"," ".join("%.0f"%d(x[int(t*SR):int((t+1)*SR)]) for t in np.arange(0,11.1,.5)))
fig,a=plt.subplots(figsize=(15,5)); a.specgram(x,NFFT=8192,noverlap=7600,Fs=SR,vmin=-150,vmax=-70); a.set_ylim(60,1400); a.set_xticks(range(13)); a.set_xticklabels([t-2 for t in range(13)]); a.axvline(6.94,color="w",lw=.5,ls=":"); plt.tight_layout(); plt.savefig("check/piano-step.png",dpi=65)
