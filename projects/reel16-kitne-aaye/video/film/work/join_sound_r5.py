"""join_sound_r5.py OUT.wav : film r5's sound = film-r4.wav, 0.40 s (12 frames) longer. Hook the same samples; at 5.30 scene 1 starts 0.40 s earlier in its own recording (stems sound/s1r7 from old film 4.20, one unbroken stretch: room, street and piano reach back), the piano fades in at 5.30 as before;
from 6.05 (0.75 to 1.00 s after the hook) it is film-r4.wav itself, 0.40 s later. Run from the reel folder: bash sound/s6/run.sh video/film/work/join_sound_r5.py OUT.wav"""
import sys,os,numpy as np,soundfile as sf
SR=48000; out=sys.argv[1]; assert not os.path.exists(out); D=round(.4*SR); a=159*1600; o=sf.read("video/film/film-r4.wav")[0]; n=round(1.2*SR); S1="sound/s1r7/stems/"; lv=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
def head(t0,n,fades=True):
    y=np.zeros((n,2)); i=round((t0-4)*SR)
    for f in ("effects","new-sounds","voice","room","music-with-tail"):
        x=sf.read(S1+f+".wav",always_2d=True)[0][i:i+n].copy()
        if f=="effects" and t0<4.5: x[:round((4.5-t0)*SR)]=0          # the last breath of the old phone's buzz
        if fades: m=round((.03 if f=="room" else .25 if f=="music-with-tail" else .002)*SR); x[:m]*=np.linspace(0,1,m)[:,None]
        y+=x
    return y
r=head(4.6,n); u,v=r[SR//2:].ravel(),o[a+SR//2:a+n].ravel(); G=(u@v)/(u@u); print("the stems are in r4 at %+.2f dB, rest %.1f dB of %.1f"%(20*np.log10(G),lv(v-G*u),lv(v)))
air=o[a:a+n]-G*r; air[round(.03*SR):]=0                                # the hook's air, out in 30 ms as before
h=head(4.2,n)*G; y=np.zeros((len(o)+D,2)); y[:a]=o[:a]; y[a+D:]=o[a:]; i,j=round(.75*SR),round(1.0*SR); w=np.linspace(1,0,j-i)[:,None]; y[a:a+i]=(h+air)[:i]; y[a+i:a+j]=h[i:j]*w+y[a+i:a+j]*(1-w)
q=np.abs(np.diff(y[a-2400:a+2400],axis=0)).max(1); print("5.30: step %.6f, usual max %.6f"%(q[2399],np.percentile(q,99))); print("cross-over, both the same sound: difference %.1f dB of %.1f"%(lv(h[i:j]-o[a+i-D:a+j-D]),lv(h[i:j])))
for t,x in (("r4",o[a-SR//2:]),("r5",y[a-SR//2:])): print(t,"0.1 s levels from 4.80:"," ".join("%.0f"%lv(x[k*4800:k*4800+4800]) for k in range(0,24)))
sf.write(out,y,SR,subtype="PCM_24"); z=sf.read(out)[0]; print(len(z)/1600,"frames; same as r4: before",np.abs(z[:a]-o[:a]).max(),"after",np.abs(z[a+j:]-o[a+j-D:]).max(),"peak %.2f"%(20*np.log10(abs(z).max())))
