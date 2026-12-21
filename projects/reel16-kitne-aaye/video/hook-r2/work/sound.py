"""sound.py snap|door OUT.wav : the hook's sound + 6.0 s of the film from 6.30, from the film's own stems, with the film's own one gain and limiter. No piano before the paper, nothing of the old hook. Run with uv (numpy, scipy, soundfile, pyloudnorm)."""
import sys,os,subprocess,numpy as np,soundfile as sf
which,out=sys.argv[1:3]; assert not os.path.exists(out),'never overwrite'; SR=48000; db=lambda x:10**(x/20); GAIN=1.3395      # dB, measured: film-r2.wav against its stems
CUT={'snap':130/30,'door':135/30}[which]; L=CUT+6.; N=round(L*SR); y=np.zeros((N,2)); PAPER=6.30
def st(f): x=sf.read(f,always_2d=True)[0]; return np.repeat(x,2,1) if x.shape[1]==1 else x
def put(f,a,b,to,fi=.004,fo=.004,g=1.):                                                                # seconds a..b of a stem, at `to` in the clip
    x=st(f)[round(a*SR):round(b*SR)].copy(); i=round(to*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:N-i]; n,m=round(fi*SR),round(fo*SR); x[:n]*=np.linspace(0,1,n)[:,None]; x[len(x)-m:]*=np.linspace(1,0,m)[:,None]; y[i:i+len(x)]+=x*g
S1='sound/s1r7/stems/'; F=lambda t:t-4.0                                                              # these stems start at film 4.00
if which=='snap':
    S='sound/s5/stems-r3/'; d=.10                                                                      # scene 5 from 0.10: her first word on the first frame
    put(S+'line-over.wav',d,1.60,0,.002); put(S+'line-snap.wav',1.44,3.45,1.44-d,.01,.08)
    for b in ('bed-room','bed-crickets'): put(S+b+'.wav',d,d+CUT+.03,0,.004,.03)
else:
    S='sound/s6/stems-r5/'; stop=3.20
    put(S+'line-subah.wav',11.20,12.14,11.20-11.20,.01,.10)                                            # "Beta..."
    put(S+'line-subah.wav',13.38,15.45,13.38-10-73/30,.05,.10)                                         # "Ek over, mere saath?"
    for b in ('bed-morning-air','bed-birds'): put(S+b+'.wav',10.35,10.35+stop,0,.01,.004)
    put(S+'fx-tick.wav',15.78,16.05,CUT-50/30-.02)                                                     # his palm / the wood, on the cut
    put(S+'bed-morning-air.wav',17.2,17.2+CUT+.03-stop,stop,.004,.03)                                  # the film's own near-silence
at=CUT-PAPER
put(S1+'voice.wav',F(5.74),F(PAPER+6),5.74+at)
for k in ('effects','new-sounds','room'): put(S1+k+'.wav',F(PAPER),F(PAPER+6),CUT,.002 if k!='room' else .03)
put(S1+'music-with-tail.wav',F(PAPER),F(PAPER+6),CUT,.12)
k=round(.12*SR); y[-k:]*=np.linspace(1,0,k)[:,None]
x=y*db(GAIN); p=subprocess.run(["ffmpeg","-v","error","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af",f"aresample=192000,alimiter=limit={db(-1.3)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}","-f","f64le","-"],input=x.tobytes(),capture_output=True,check=True).stdout
z=np.frombuffer(p,"<f8").reshape(-1,2); z=np.vstack([z,np.zeros((max(0,N-len(z)),2))])[:N]; sf.write(out,z,SR,subtype='PCM_24')
ref=sf.read('video/film/film-r2.wav',always_2d=True)[0]; a,b=round((CUT+.5)*SR),round((CUT+5.5)*SR); q=ref[round((PAPER+.5)*SR):][:b-a]; e=z[a:b]-q; r=lambda v:20*np.log10(np.sqrt(np.mean(v**2))+1e-9)
print(which,'%.3f s, peak %.2f; after the cut against the film: %.1f dB, difference %.1f dB'%(len(z)/SR,20*np.log10(abs(z).max()),r(q),r(e)))
print(' '.join('%.1f:%.0f'%(t,r(z[round(t*SR):round((t+.1)*SR)])) for t in np.arange(0,CUT+.6,.1)))
