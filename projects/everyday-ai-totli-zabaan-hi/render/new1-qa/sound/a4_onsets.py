"""Actual sound onsets on the film timeline: S1 layers, S4 foley/voice near hits, S5 layers matched into the film mix."""
import json, numpy as np, soundfile as sf
from scipy.signal import fftconvolve
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'; Q=f'{P}/render/new1-qa/sound'; SR=48000
rd=lambda p: sf.read(p,dtype='float64',always_2d=True)[0]
film=rd(f'{P}/build/new1/film-NEW1.wav')
def env(x, hop=0.002):
    h=int(hop*SR); m=x.mean(1) if x.ndim>1 else x; n=len(m)//h
    return 10*np.log10((m[:n*h].reshape(n,h)**2).mean(1)+1e-20), hop
def onset(x, a, b, rel=-20):
    """first 2 ms frame in [a,b] s within rel dB of the window max"""
    e,h=env(x[int(a*SR):int(b*SR)]); pk=e.max(); i=int(np.argmax(e>pk+rel)); return a+i*h, pk, a+int(np.argmax(e))*h
rows=[]
# S1 layers (stem time = film time)
for k,t in [('pat1',5.71),('pat2',6.31),('pat3',6.98),('pat4',7.71),('button',16.05),('latch',21.26),('door',21.4),('lone1',23.3),('lone2',25.4),('lone3',26.5)]:
    x=rd(f'{P}/audio-s1-light/stems-S1-L5/layer-{k}.wav'); o,pk,tp=onset(x,t-0.3,t+0.8)
    rows.append(dict(ev='S1 '+k,cue=t,onset=round(o,3),peak_t=round(tp,3),peak_dB=round(pk,1)))
# S4 foley/voices (S4 t + 28.4); stems are scene time
fo=rd(f'{P}/audio-s4-light/stems-S4-L2/foley.wav'); vo=rd(f'{P}/audio-s4-light/stems-S4-L2/voices.wav')
for k,t,src in [('tick',5.9,fo),('clank',6.2,fo),('roll',6.62,fo),('press1',11.2,fo),('rel1',11.52,fo),('press2',12.6,fo),('rel2',13.05,fo),('cord',14.12,fo),('pull',15.95,fo),('heel',17.45,fo),('tablet',22.15,fo),('lift',22.25,fo),('sw1',23.25,vo),('drop',23.45,fo),('sw2',23.93,vo)]:
    o,pk,tp=onset(src,t-0.12,t+0.25)
    rows.append(dict(ev='S4 '+k,cue=round(t+28.4,3),onset=round(o+28.4,3),peak_t=round(tp+28.4,3),peak_dB=round(pk,1)))
# S5: v10 layer stems (UNCUT scene time base = t0 49.9); match each into the film around the predicted time
def pred(u):
    if u<=104.07: return u-32.358
    f4=u-9.626
    if f4<=94.767: return f4-3.867-19.5
    if f4<=96.767: return f4-3.867-1.367-19.5
    return f4-5.801-19.5
CU={h['id']:h['t'] for h in json.load(open(f'{P}/audio-s4-s5/cues-S4S5v10.json'))['hits']}
for k in ['h1','h2','h3','s0','s1','s2','s3','s4','s5','t1','t2','t3','t4','t6','t8','t9a','t9b','s10']:
    x=rd(f'{P}/audio-s4-s5/stems-S4S5v10/layer-{k}.wav').mean(1); uc=CU[k]
    e,h=env(x); pk=e.max(); i0=int(np.argmax(e>pk-20)); u=uc
    seg=x[max(0,int((i0*h-0.02)*SR)):int((i0*h+0.3)*SR)]
    p=pred(u); a,b=p-0.6,p+0.6; ref=film[int(a*SR):int(b*SR)].mean(1)
    c=fftconvolve(ref,seg[::-1],'valid'); nrm=np.sqrt(fftconvolve(ref**2,np.ones(len(seg)),'valid'))*np.sqrt((seg**2).sum())+1e-12
    cc=c/nrm; j=int(np.argmax(cc)); found=a+j/SR+min(0.02,i0*h)
    rows.append(dict(ev='S5 '+k,uncut=round(u,3),pred=round(p,3),found=round(found,3),corr=round(float(cc[j]),2),peak_dB=round(pk,1)))
json.dump(rows,open(f'{Q}/a4-onsets.json','w'),indent=0)
for r in rows: print(r)
