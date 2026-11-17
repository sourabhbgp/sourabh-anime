import numpy as np, librosa
REF="projects/thoda-waqt-hi/audio/S1/music-cands/11-ref-harrykehl-PRIVATE.wav"
OFF=123.2015; t0=136
y,sr=librosa.load(REF,sr=44100,mono=True,offset=t0-OFF,duration=16)
hop=64
on=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
on/=on.max()
pk=librosa.onset.onset_detect(onset_envelope=on,sr=sr,hop_length=hop,units='frames')
print("full-band onsets (song s, rel strength):")
print(" ".join(f"{librosa.frames_to_time(p,sr=sr,hop_length=hop)+t0:.3f}({on[p]:.2f})" for p in pk if 141<=librosa.frames_to_time(p,sr=sr,hop_length=hop)+t0<=150.5 and on[p]>0.12))
# bass envelope xcorr: template around 143.549
S=np.abs(librosa.stft(y,n_fft=4096,hop_length=hop))
f=librosa.fft_frequencies(sr=sr,n_fft=4096)
lo=np.log(S[(f>40)&(f<220)].sum(0)+1e-6)
def tf(t): return int(round((t-t0)*sr/hop))
T=lo[tf(143.35):tf(143.95)]; T=T-T.mean()
best=[]
for c in np.arange(147.9,148.6,0.002):
    X=lo[tf(c-0.199):tf(c-0.199)+len(T)]; X=X-X.mean()
    best.append((T@X/np.linalg.norm(T)/np.linalg.norm(X),c))
best.sort(reverse=True); print("bass env match of the 143.549 strike near 148.x:", [(round(c,3),round(r,3)) for r,c in best[:5]])
# full mel match too
M=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=sr,hop_length=hop,n_mels=64,n_fft=4096))
T=M[:,tf(143.45):tf(143.85)]; T=T-T.mean()
best=[]
for c in np.arange(147.9,148.6,0.002):
    a=tf(c-0.099); X=M[:,a:a+T.shape[1]]; X=X-X.mean()
    best.append(((T*X).sum()/np.linalg.norm(T)/np.linalg.norm(X),c))
best.sort(reverse=True); print("mel match of 143.45-143.85 placed at strike:", [(round(c,3),round(r,3)) for r,c in best[:5]])
# fine chroma 147.6-148.6 per 0.05
C=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=512)
names='C C# D Eb E F F# G Ab A Bb B'.split()
for a in np.arange(147.8,148.6,0.05):
    i=int((a-t0)*sr/512); j=int((a+0.05-t0)*sr/512)+1
    c=C[:,i:j].mean(1); print(f" {a:.2f}", " ".join(names[k] for k in np.argsort(-c)[:3]), f"{20*np.log10(np.sqrt(np.mean(y[int((a-t0)*sr):int((a+.05-t0)*sr)]**2))):.1f}")
