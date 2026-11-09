"""Align S6 (stems-B) and S7-8 narrator (stems-n-v4-N-v4-2) stems to the film; per-line voice over music; narrator."""
import json, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, lfilter
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; Q=f'{P}/render/new1-qa/sound'; SR=48000
rd=lambda p: sf.read(p,dtype='float64',always_2d=True)[0]
film=rd(f'{P}/build/new1/film-NEW1.wav')
b1,a1=[1.53512485958697,-2.69169618940638,1.19839281085285],[1.0,-1.69065929318241,0.73248077421585]
b2,a2=[1.0,-2.0,1.0],[1.0,-1.99004745483398,0.99007225036621]
kw=lambda x: lfilter(b2,a2,lfilter(b1,a1,x,axis=0),axis=0)
def L(x,a,b): y=kw(x[max(0,int(a*SR)):int(b*SR)]); return float(-0.691+10*np.log10((y**2).mean(0).sum()+1e-20))
def locate(stem, s_a, s_b, f_a, f_b):
    seg=stem[int(s_a*SR):int(s_b*SR)].mean(1); ref=film[int(f_a*SR):int(f_b*SR)].mean(1)
    c=fftconvolve(ref, seg[::-1], 'valid'); i=int(np.argmax(np.abs(c)))
    off=f_a + i/SR - s_a   # film time = stem time + off
    y=film[int((s_a+off)*SR):int((s_a+off)*SR)+len(seg)].mean(1); g=(y*seg).sum()/(seg*seg).sum()
    r=10*np.log10(((y-g*seg)**2).sum()/(y**2).sum())
    return off, 20*np.log10(abs(g)), r
out={}
S6={k:rd(f'{P}/audio-s6/stems-B/{k}.wav') for k in ['pre-limiter','voices','music','tape','room','foley']}
off6,g6,r6=locate(S6['pre-limiter'],9.0,13.0,70,140); out['S6']=dict(film_offset=round(off6,4),gain_dB=round(g6,2),resid_dB=round(r6,1))
T6=json.load(open(f'{P}/audio-s6/scene6-timing-B.json'))
rows=[]
for ln in T6['lines']:
    a,b=ln['start'],ln['end']; v=L(S6['voices'],a,b); t=L(S6['tape'],a,b); m=L(S6['music'],a,b)
    rows.append(dict(id=ln['id'],film=[round(a+off6,2),round(b+off6,2)],voices=round(v,1),tape=round(t,1),music=round(m,1),voice_over_music=round(max(v,t)-m,1),mix=round(L(film,a+off6,b+off6),1)))
out['S6_lines']=rows
N={k:rd(f'{P}/audio-s7/stems-n-v4-N-v4-2/{k}.wav') for k in ['pre-limiter','voices','music','narrator','room','foley']}
offN,gN,rN=locate(N['pre-limiter'],30.0,36.0,120,149.6); out['S78']=dict(film_offset=round(offN,4),gain_dB=round(gN,2),resid_dB=round(rN,1))
TN=json.load(open(f'{P}/audio-s7/scene78-timing.json'))
rows=[]
for ln in TN['lines']:
    a,b=ln['start'],ln['end']; v=L(N['voices'],a,b); m=L(N['music'],a,b)
    rows.append(dict(id=ln['id'],film=[round(a+offN,2),round(b+offN,2)],voice=round(v,1),music=round(m,1),over=round(v-m,1),mix=round(L(film,a+offN,b+offN),1)))
TV=json.load(open(f'{P}/audio-s7/scene78n-v4-timing.json'))['narrator']
for nm,(a,b) in [('narrator s1',TV['sentence_1']),('narrator s2',TV['sentence_2']),('narrator all',(TV['start'],TV['end']))]:
    v=L(N['narrator'],a,b); m=L(N['music'],a,b); r=L(N['room'],a,b)
    rows.append(dict(id=nm,film=[round(a+offN,2),round(b+offN,2)],voice=round(v,1),music=round(m,1),over=round(v-m,1),room=round(r,1),mix=round(L(film,a+offN,b+offN),1)))
# narrator, voice-active 0.4 s frames only
nar=kw(N['narrator']); mu=kw(N['music']); fr=int(0.4*SR); ov=[]
for i in range(int(TV['start']*SR),int(TV['end']*SR)-fr,fr//2):
    ve=10*np.log10((nar[i:i+fr]**2).mean(0).sum()+1e-20); me=10*np.log10((mu[i:i+fr]**2).mean(0).sum()+1e-20)
    if ve>-35: ov.append(ve-me)
out['narrator_voiced_frames_over_music']=dict(n=len(ov),min=round(min(ov),1),p10=round(float(np.percentile(ov,10)),1),median=round(float(np.median(ov)),1))
out['S78_lines']=rows
json.dump(out,open(f'{Q}/a3-late.json','w'),indent=1)
print(json.dumps(out,indent=1))
