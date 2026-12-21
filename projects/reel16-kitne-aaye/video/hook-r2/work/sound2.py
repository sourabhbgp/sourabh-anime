"""sound2.py OUT.wav : snap-r2's sound (hook 135 frames = 4.5 s) + 6.0 s of the film from 6.30. Voices, room, crickets, the ball and the roll come from the film's own stems, with the film's gain and limiter. Run with uv (numpy, scipy, soundfile)."""
import sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
out=sys.argv[1]; assert not os.path.exists(out),'never overwrite'; SR=48000; db=lambda x:10**(x/20); GAIN=1.3395; CUT=4.5; L=CUT+6.; N=round(L*SR); y=np.zeros((N,2)); PAPER=6.30
def st(f): x=sf.read(f,always_2d=True)[0]; return np.repeat(x,2,1) if x.shape[1]==1 else x
def add(x,to,fi=.004,fo=.004,g=1.):
    x=x.copy(); i=round(to*SR)
    if i<0: x=x[-i:]; i=0
    x=x[:N-i]; n,m=round(fi*SR),round(fo*SR); x[:n]*=np.linspace(0,1,n)[:,None]; x[len(x)-m:]*=np.linspace(1,0,m)[:,None]; y[i:i+len(x)]+=x*g
cut=lambda f,a,b:st(f)[round(a*SR):round(b*SR)]
put=lambda f,a,b,to,*k:add(cut(f,a,b),to,*k)
S='sound/s5/stems-r3/'; d=.10; e=.14
put(S+'line-over.wav',d,1.48,0,0,.06)
v=cut(S+'line-snap.wav',1.44,3.45); t=np.arange(len(v))/SR+1.44; v=v*db(np.interp(t,[1.44,1.72,1.80],[2.,2.,0]))[:,None]; add(v,1.44-e,.01,.08)      # "Dikhta" 2 dB up
bed=sum(cut(S+f'bed-{b}.wav',d,d+CUT) for b in ('room','crickets')); t=np.arange(len(bed))/SR; bed=bed*db(np.interp(t,[2.6,3.02,3.9,4.4,4.5],[0,-12,-12,-6,-12]))[:,None]; add(bed,0,.004,.02)    # the quiet comes down for the ball
B='sound/s6/stems-r5/'; ball=[20.0,20.63,21.09]                                                      # the ball's first three bounces in the film's last scene
hits=[93/30,105/30,113/30]; bs=[cut(B+'fx-ball.wav',a-.012,a+.30) for a in ball]
for b,h in zip(bs,hits): add(b,h-.012,.002,.08,db(3))
r=cut(B+'fx-roll.wav',21.61,21.61+.32); add(r,hits[2]+.02,.02,.12)
# the breath in: the same room and the first two bounces backwards, soft, dark, swelling, gone before the paper
rev=np.zeros((round(.56*SR),2)); k=round(.02*SR)
for b,at,g in ((bs[1],.0,.6),(bs[0],.25,1.)): z=b[::-1]*db(-7)*g; i=round(at*SR); n=min(len(z),len(rev)-i); rev[i:i+n]+=z[:n]
rg=np.random.default_rng(3); room=cut(S+'bed-room.wav',5.,5.+.56)[::-1]; room=room/np.sqrt(np.mean(room**2))*db(-27); w=np.arange(len(rev))/len(rev)
rev=sosfiltfilt(butter(2,2600,'low',fs=SR,output='sos'),rev+room*(w**2.2)[:,None],axis=0); add(rev,3.89,.04,.05)
S1='sound/s1r7/stems/'; F=lambda t:t-4.0; at=CUT-PAPER; late=.04                                     # "Papa!" 0.04 later than in the film, so that it rises out of the breath; the film's own times from the paper on
put(S1+'voice.wav',F(5.74),F(6.22),5.74+at+late,.004,.01); put(S1+'voice.wav',F(PAPER-.02),F(PAPER+6),CUT-.02,.01)
for q in ('effects','new-sounds','room'): put(S1+q+'.wav',F(PAPER),F(PAPER+6),CUT,.002 if q!='room' else .03)
put(S1+'music-with-tail.wav',F(PAPER),F(PAPER+6),CUT,.12)
k=round(.12*SR); y[-k:]*=np.linspace(1,0,k)[:,None]
x=y*db(GAIN); p=subprocess.run(["ffmpeg","-v","error","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-af",f"aresample=192000,alimiter=limit={db(-1.3)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}","-f","f64le","-"],input=x.tobytes(),capture_output=True,check=True).stdout
z=np.frombuffer(p,"<f8").reshape(-1,2); z=np.vstack([z,np.zeros((max(0,N-len(z)),2))])[:N]; sf.write(out,z,SR,subtype='PCM_24')
ref=sf.read('video/film/film-r2.wav',always_2d=True)[0]; a,b=round((CUT+.5)*SR),round((CUT+5.5)*SR); q=ref[round((PAPER+.5)*SR):][:b-a]; r=lambda v:20*np.log10(np.sqrt(np.mean(v**2))+1e-9)
print('%.3f s, peak %.2f; after the cut against the film: difference %.1f dB (film %.1f)'%(len(z)/SR,20*np.log10(abs(z).max()),r(z[a:b]-q),r(q)))
print(' '.join('%.2f:%.0f'%(t,r(z[round(t*SR):round((t+.05)*SR)])) for t in np.arange(1.2,CUT+.3,.05)))
v=st(S1+'voice.wav'); print('papa tail',' '.join('%.2f:%.0f'%(t,r(v[round(F(t)*SR):round(F(t+.03)*SR)])) for t in np.arange(5.7,6.42,.03)))
print('ball stem',' '.join('%.2f:%.0f'%(t,r(st(B+'fx-ball.wav')[round(t*SR):round((t+.05)*SR)])) for t in np.arange(19.95,21.2,.05)))
