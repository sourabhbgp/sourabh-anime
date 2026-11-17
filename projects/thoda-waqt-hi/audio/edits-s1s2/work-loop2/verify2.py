import numpy as np, librosa, soundfile as sf
m,sr=sf.read("music-only-endE2.wav"); m=m.mean(1); SR=22050
y=librosa.resample(m,orig_sr=sr,target_sr=SR)
pr=np.load("work-loop2/probe_music.npy")    # Edits' song run on to 152 (same offset), reel time
db=lambda v:20*np.log10(np.sqrt(np.mean(v**2))+1e-9)
seg=lambda x,a,b:x[int(a*SR):int(b*SR)]
print("music layer dB per 0.1 s 37.0-42.0:")
print(" ".join(f"{t:.1f}:{db(seg(y,t,t+.1)):.0f}" for t in np.arange(37.0,42.0,0.1)))
print("original vs Edits' own song 37.0-38.4 corr:", round(float(np.corrcoef(seg(y,37.0,38.4),seg(pr,37.0,38.4))[0,1]),3))
# repeat vs the loop's first pass: original F at 34.582 (143.549-108.967); repeat strike measured below
hop=64
def bass(x):
    S=np.abs(librosa.stft(x,n_fft=2048,hop_length=hop)); f=librosa.fft_frequencies(sr=SR,n_fft=2048)
    return np.log(S[(f>40)&(f<220)].sum(0)+1e-6)
lo=bass(seg(y,30,44)); T=lo[int((34.383-30)*SR/hop):int((34.983-30)*SR/hop)]; T=T-T.mean()
r=[]
for i in range(int((38.6-30)*SR/hop),int((39.4-30)*SR/hop)):
    X=lo[i:i+len(T)]; X=X-X.mean(); r.append((T@X/np.linalg.norm(T)/np.linalg.norm(X),30+i*hop/SR+0.199))
b=max(r); print(f"repeat F strike at {b[1]:.3f} (r {b[0]:.3f}); the song's own next strike 147.959 -> {147.959-108.967:.3f}")
s=b[1]
for w in (0.6,1.5):
    a1=seg(y,s,s+w); a0=seg(y,34.582,34.582+w)
    print(f"repeat vs first pass, {w}s from the strike: corr {np.corrcoef(a1,a0)[0,1]:.3f}, level {db(a1)-db(a0):+.1f} dB")
o=librosa.onset.onset_strength(y=seg(y,37,41),sr=SR,hop_length=hop); o/=o.max()
pk=librosa.onset.onset_detect(onset_envelope=o,sr=SR,hop_length=hop)
print("onsets 38.4-39.3:",[(round(37+librosa.frames_to_time(p,sr=SR,hop_length=hop),3),round(float(o[p]),2)) for p in pk if 38.4<37+librosa.frames_to_time(p,sr=SR,hop_length=hop)<39.3])
names='C C# D Eb E F F# G Ab A Bb B'.split(); tri={}
for k in range(12):
    for q,iv in (('',(0,4,7)),('m',(0,3,7))):
        v=np.zeros(12); v[[(k+i)%12 for i in iv]]=1; tri[names[k]+q]=v/np.linalg.norm(v)
C=librosa.feature.chroma_cqt(y=seg(y,34,42),sr=SR,hop_length=512)
print("chords (0.3 s):"," ".join(f"{t:.1f}:{max(tri,key=lambda k:tri[k]@C[:,int((t-34)*SR/512):int((t+.3-34)*SR/512)].mean(1))}" for t in np.arange(34.6,41.5,0.3)))
print("Eb/Ab section present? max level 38.75-38.95:",round(db(seg(y,38.75,38.95)),1))
