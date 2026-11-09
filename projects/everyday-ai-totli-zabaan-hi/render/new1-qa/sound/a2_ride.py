"""Effective gain on the music (film music-only minus raw track at the same position) around both joins."""
import numpy as np, soundfile as sf
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; Q=f'{P}/render/new1-qa/sound'; SR=48000
rd=lambda p: sf.read(p,dtype='float64',always_2d=True)[0]
mus=rd(f'{Q}/music-S1S4-film.wav'); itm=rd(f'{P}/build/new1/cache/in-this-moment.wav'); wnd=rd(f'{P}/build/new1/cache/wounded.wav')
def lv(x,a,b): y=x[int(a*SR):int(b*SR)]; return 10*np.log10((y**2).mean()+1e-20)
print('join1: t, film music, raw track (pos=t-12.82), diff')
for t in np.arange(25.0,31.81,0.2):
    m=lv(mus,t-.2,t+.2); r=lv(itm,t-12.82-.2,t-12.82+.2); print(f'{t:5.1f} {m:7.1f} {r:7.1f} {m-r:6.1f}')
print('join2: pos = t - 66.8 + 70.3')
for t in np.arange(62.0,70.01,0.2):
    m=lv(mus,t-.2,t+.2); r=lv(wnd,t-66.8+70.3-.2,t-66.8+70.3+.2); print(f'{t:5.1f} {m:7.1f} {r:7.1f} {m-r:6.1f}')
