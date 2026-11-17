import numpy as np, librosa
REF="projects/thoda-waqt-hi/audio/S1/music-cands/11-ref-harrykehl-PRIVATE.wav"
OFF=123.2015; t0=136
y,sr=librosa.load(REF,sr=22050,mono=True,offset=t0-OFF,duration=16)
hop=256
C=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=hop)
M=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=sr,hop_length=hop,n_mels=64))
fr=lambda t:int(round((t-t0)*sr/hop))
def cs(X,a,b,n):
    A=X[:,fr(a):fr(a)+n].flatten(); B=X[:,fr(b):fr(b)+n].flatten(); A=A-A.mean(); B=B-B.mean()
    return float(A@B/np.linalg.norm(A)/np.linalg.norm(B))
F1,F2=143.549,148.304
print("pre-F windows: song before 148.304 vs before 143.549 (same offset back)")
for w in (0.3,0.6,1.2,1.8,2.4):
    n=int(w*sr/hop)
    print(f"  last {w}s: chroma {cs(C,F2-w,F1-w,n):.2f} mel {cs(M,F2-w,F1-w,n):.2f}")
print("post-F: after 148.304 vs after 143.549")
for w in (0.6,1.2,2.4,3.0):
    n=int(w*sr/hop); print(f"  first {w}s: chroma {cs(C,F2,F1,n):.2f} mel {cs(M,F2,F1,n):.2f}")
# per-beat chroma similarity, beats of 0.594 back from each F
print("per beat back from F (beat k before): chroma, mel")
for k in range(1,9):
    n=int(0.594*sr/hop)
    print(f"  beat -{k}: {cs(C,F2-0.594*k,F1-0.594*k,n):.2f} {cs(M,F2-0.594*k,F1-0.594*k,n):.2f}")
# where in the loop does the turnaround material best match? slide 0.6s windows of 147.1-148.3 over 140-146.5
print("best match in 139-146.6 for each turnaround beat:")
for a in np.arange(146.53,148.30,0.594):
    n=int(0.594*sr/hop)
    r=[(cs(C,a,b,n),cs(M,a,b,n),b) for b in np.arange(139,146.6,0.02)]
    r.sort(reverse=True); print(f"  {a:.2f}: chroma", [(round(b,2),round(c,2),round(m,2)) for c,m,b in r[:3]])
