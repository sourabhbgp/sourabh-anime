import soundfile as sf, numpy as np, sys
from scipy import signal
SR=48000; T0=49.9
x=sf.read('audio-s4-s5/mix-film-F2-final.wav',dtype='float32',always_2d=True)[0].mean(1)
def spec(t,w=0.12):
    i=int(round(t*SR)); seg=x[i:i+int(w*SR)]*np.hanning(int(w*SR))
    S=np.abs(np.fft.rfft(seg,8192))[:int(8000/SR*8192)]
    # 1/3-octave-ish bands
    edges=np.unique(np.geomspace(3,len(S)-1,40).astype(int))
    return np.log10(np.array([S[a:b].mean() for a,b in zip(edges[:-1],edges[1:])])+1e-9)*20
def cost(ta,tb):
    return float(np.mean(np.abs(spec(ta-0.12)-spec(tb-0.12)))+np.mean(np.abs(spec(ta)-spec(tb))))
A0,A1,B0,B1=[int(v) for v in sys.argv[1:5]]; off=float(sys.argv[5]) if len(sys.argv)>5 else T0
res=[]
for A in range(A0,A1+1):
    for B in range(B0,B1+1):
        res.append((cost(off+A/30,off+B/30),A,B,B-A))
res.sort()
LMIN=int(sys.argv[6]) if len(sys.argv)>6 else 0; LMAX=int(sys.argv[7]) if len(sys.argv)>7 else 9999
res=[r for r in res if LMIN<=r[3]<=LMAX]
for r in res[:8]: print('cost %.2f A %d B %d L %d (%.3f s) film %.3f-%.3f'%(r[0],r[1],r[2],r[3],r[3]/30,off+r[1]/30,off+r[2]/30))
