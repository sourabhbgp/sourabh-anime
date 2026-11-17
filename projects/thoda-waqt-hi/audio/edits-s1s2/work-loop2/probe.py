import numpy as np, subprocess, librosa
def dec(p):
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-vn","-ac","1","-ar","22050","-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
SR=22050; SONG=108.967
p=dec("work-loop2/probe-song-to-152.mp4"); m=dec("S1S2-master-cut-endE2-30fps.mp4")
n=min(len(p),len(m)); mu=(p[:n]-m[:n])
np.save("work-loop2/probe_music.npy",mu)
y=mu[int(33*SR):int(43.5*SR)]; t0=33
names='C C# D Eb E F F# G Ab A Bb B'.split()
tri={}
for k in range(12):
    for q,iv in (('',(0,4,7)),('m',(0,3,7)),('7',(0,4,7,10))):
        v=np.zeros(12); v[[(k+i)%12 for i in iv]]=1; tri[names[k]+q]=v/np.linalg.norm(v)
C=librosa.feature.chroma_cqt(y=y,sr=SR,hop_length=256)
print("reel  src     chord  top3        dB")
for a in np.arange(36.8,43.0,0.2):
    i=int((a-t0)*SR/256); j=int((a+.2-t0)*SR/256); c=C[:,i:j].mean(1); c/=np.linalg.norm(c)
    seg=y[int((a-t0)*SR):int((a+.2-t0)*SR)]
    print(f"{a:.1f} {a+SONG:.2f}  {max(tri,key=lambda k:tri[k]@c):5s} {' '.join(names[k] for k in np.argsort(-c)[:3]):10s} {20*np.log10(np.sqrt(np.mean(seg**2))+1e-9):6.1f}")
hop=64
S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop)); f=librosa.fft_frequencies(sr=SR,n_fft=2048)
lo=np.log(S[(f>40)&(f<220)].sum(0)+1e-6)
fr=lambda t:int(round((t-t0)*SR/hop))
T=lo[fr(143.35-SONG):fr(143.95-SONG)]; T=T-T.mean()
res=[]
for c in np.arange(38.0,43.0,0.002):
    X=lo[fr(c-0.199):fr(c-0.199)+len(T)]
    if len(X)<len(T): break
    X=X-X.mean(); res.append((T@X/np.linalg.norm(T)/np.linalg.norm(X),c))
res.sort(reverse=True)
seen=[]
for r,c in res:
    if all(abs(c-s)>0.3 for _,s in seen): seen.append((r,c))
    if len(seen)==6: break
print("F-strike (bass template of the loop's own strike, Edits audio) matches:",[(round(c,3),round(c+SONG,3),round(float(r),3)) for r,c in sorted(seen,key=lambda x:x[1])])
o=librosa.onset.onset_strength(y=y,sr=SR,hop_length=hop); o/=o[fr(36.5):fr(43)].max()
pk=librosa.onset.onset_detect(onset_envelope=o,sr=SR,hop_length=hop)
print("onsets:"," ".join(f"{t0+librosa.frames_to_time(q,sr=SR,hop_length=hop):.3f}({o[q]:.2f})" for q in pk if 37.3<t0+librosa.frames_to_time(q,sr=SR,hop_length=hop)<43 and o[q]>0.15))
