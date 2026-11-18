import numpy as np, wave
sr=48000
def rd(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float64)/32768
    return x.reshape(-1,2)
e=rd('expF.wav'); m=rd('masF.wav'); n=min(len(e),len(m)); e=e[:n]; m=m[:n]
# align on 0.3-7.6 s (no song there)
a=e[int(.3*sr):int(7.6*sr),0]; b=m[int(.3*sr):int(7.6*sr),0]
N=1<<int(np.ceil(np.log2(2*len(a))))
c=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N)),N); lag=int(np.argmax(c)); lag=lag if lag<N//2 else lag-N
m2=np.roll(m,lag,axis=0); b2=m2[int(.3*sr):int(7.6*sr),0]; g=float(np.dot(a,b2)/np.dot(b2,b2))
mus=e-g*m2; mas=g*m2
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
print('lag',lag,'gain',round(g,4))
print('music layer 35.3-41.3 dB', round(db(mus[int(35.3*sr):int(41.3*sr)]),1), ' 16.9-23.3', round(db(mus[int(16.9*sr):int(23.3*sr)]),1))
print('master 33.8-45 above -34 dB:', ' '.join(f'{t:.1f}' for t in np.arange(33.8,45,.1) if db(mas[int(t*sr):int((t+.1)*sr)])>-34))
def cut(x,t0,t1,d=0.2):
    i0,i1,k=int(round(t0*sr)),int(round(t1*sr)),int(d*sr)
    r=np.linspace(0,1,k)[:,None]
    bl=x[i0-k:i0]*(1-r)+x[i1-k:i1]*r
    return np.concatenate([x[:i0-k],bl,x[i1:]])
A=(606/30,687/30); C=(967/30,1012/30); M=(35.25,36.75)
o_m=cut(cut(mas,*C),*A); o_s=cut(cut(mus,*M),*A)
k=min(len(o_m),len(o_s)); out=o_m[:k]+o_s[:k]
print('len s',k/sr,'peak',round(float(np.abs(out).max()),3))
w=wave.open('preview.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close()
# report levels around the joins
mono=out.mean(1)
for a_,b_ in [(19.4,21.6),(28.6,33.0)]:
    print(' '.join(f'{t:.1f}:{db(mono[int(t*sr):int((t+.1)*sr)]):.0f}' for t in np.arange(a_,b_,.1)))
