"""gapqa: 10 ms music-layer envelope across the E2 loop join, vs the song's own continuation (probe)."""
import sys, numpy as np, soundfile as sf, librosa
f = sys.argv[1] if len(sys.argv)>1 else "music-only-endE2.wav"
m,sr=sf.read(f); m=m.mean(1); SR=22050
y=librosa.resample(m,orig_sr=sr,target_sr=SR)
pr=np.load("work-loop2/probe_music.npy")
db=lambda v:20*np.log10(np.sqrt(np.mean(v**2))+1e-9)
seg=lambda x,a,b:x[int(a*SR):int(b*SR)]
a0,a1=float(sys.argv[2]) if len(sys.argv)>2 else 37.5, float(sys.argv[3]) if len(sys.argv)>3 else 39.4
print("t      export  song(probe)")
for t in np.arange(a0,a1,0.01):
    print(f"{t:.2f} {db(seg(y,t,t+.01)):7.1f} {db(seg(pr,t,t+.01)):7.1f}")
hop=64
for nm,x in (("export",y),("song",pr)):
    o=librosa.onset.onset_strength(y=seg(x,34,42),sr=SR,hop_length=hop); o/=o.max()
    pk=librosa.onset.onset_detect(onset_envelope=o,sr=SR,hop_length=hop)
    print(nm,"onsets 34-42 (>0.15):"," ".join(f"{34+librosa.frames_to_time(p,sr=SR,hop_length=hop):.3f}({o[p]:.2f})" for p in pk if o[p]>0.15))
