"""join_sound_r4.py OUT.wav : the whole film r4's sound (4241 frames, 141.367 s). Run from the reel folder: bash sound/s6/run.sh video/film/work/join_sound_r4.py OUT.wav
0 to 159 the push hook r7, then scene 1 without the old phone's buzz (hook-push-r7-into-film.wav), over into film-r2.wav; from scene 3 the scenes' own wavs, end to end, nothing overlaps.
hook-push-r7* and film-r2.wav carry the film gain of 1.3395 dB already: it is taken off, so that all parts stand at the scenes' level; then ONE gain and a 4x oversampled limiter for the whole film."""
import sys,subprocess,os,json,numpy as np,soundfile as sf,pyloudnorm as pl
SR=48000; F=1600; G0=1.3395; out=sys.argv[1]; assert not os.path.exists(out),"never overwrite"
db=lambda x:10**(x/20); lv=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); I=lambda x:pl.Meter(SR).integrated_loudness(x)
def rd(f): x,r=sf.read(f,always_2d=True); assert r==SR,f; return np.repeat(x,2,1) if x.shape[1]==1 else x
P=[("hook",0,159),("s1-s2",159,1328),("s3",1487,426),("s4",1913,696),("s5",2609,612),("s6",3221,1020)]; T=4241*F
y=np.zeros((T,2)); h=rd("sound/hook-push/hook-push-r7-into-film.wav")*db(-G0); o=rd("video/film/film-r2.wav")[138*F:1466*F]*db(-G0); a=159*F
d=h[a:]-o[:len(h)-a]; print("into-film minus film-r2, dB per 0.5 s (film "+str([round(lv(d[k:k+24000])) for k in range(0,len(d)-23999,24000)])+") level",[round(lv(o[k:k+24000])) for k in range(0,len(d)-23999,24000)])
y[:a]=h[:a]; y[a:a+len(o)]=o; i,j=a+round(4.0*SR),a+round(4.5*SR); w=np.linspace(1,0,j-i)[:,None]; y[a:i]=h[a:i]; y[i:j]=h[i:j]*w+o[i-a:j-a]*(1-w)
W={"s3":"sound/s3-r3/s3-r3.wav","s4":"sound/s4-r8/s4-r8.wav","s5":"sound/s5-r4/s5-r4.wav","s6":"sound/s6-r7/s6-r7.wav"}
for n,s,l in P[2:]: x=rd(W[n]); assert len(x)==l*F,(n,len(x)/F,l); y[s*F:(s+l)*F]=x
for n,s,l in P[1:]:
    q=s*F; e=np.abs(np.diff(y[q-2400:q+2400],axis=0)).max(1); print(f"join {n} {s/30:.3f} s: step {e[2399]:.6f}, usual max {np.percentile(e,99):.6f} | 0.1 s levels","".join(" %.0f"%lv(y[q+k*4800:q+(k+1)*4800]) for k in range(-10,10)),"| 2 ms round it","".join(" %.0f"%lv(y[q+k*96:q+(k+1)*96]) for k in range(-6,6)))
def lim(x,c):
    p=subprocess.run(["ffmpeg","-v","error","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af",f"aresample=192000,alimiter=limit={db(c)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}","-f","f64le","-"],input=x.astype("<f8").tobytes(),capture_output=True,check=True).stdout; z=np.frombuffer(p,"<f8").reshape(-1,2); return np.vstack([z,np.zeros((max(0,len(x)-len(z)),2))])[:len(x)]
i0=I(y); g=-14-i0
for _ in range(3): z=lim(y*db(g),-1.4); g+=-14.2-I(z)
z=lim(y*db(g),-1.4); w=round(.05*SR); red=np.array([lv(z[k:k+w])-lv(y[k:k+w]*db(g)) for k in range(0,T-w,w)])
print("before %.1f LUFS, gain %+.2f dB (r2 had +1.34), after %.2f LUFS, peak %.2f | limiter holds %d of %d windows by more than 0.5 dB, deepest %.1f dB at %.2f s"%(i0,g,I(z),20*np.log10(abs(z).max()),(red<-.5).sum(),len(red),red.min(),red.argmin()*.05))
for n,s,l in P: print(n,"%.1f LUFS"%I(z[s*F:(s+l)*F]))
sf.write(out,z,SR,subtype="PCM_24"); print(out,len(z)/SR,len(z)/F)
