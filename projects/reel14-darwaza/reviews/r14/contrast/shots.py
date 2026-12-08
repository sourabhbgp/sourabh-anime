import json, numpy as np
r=json.load(open('frames.json')); cam=json.load(open('../../../video/r13/darwaza-r13-cam.json'))
N=len(r)
def tag(i):
    t=[x[0] for x in cam[str(i)]]; return t[-1] if t else '-'
b=set([0])
prev=None
for i in range(N):
    t=tuple(x[0] for x in cam[str(i)])
    if t!=prev and len(t)==1: b.add(i)
    prev=t
for x in r:
    if x['diff']>25: b.add(x['f'])
b=sorted(b); m=[b[0]]
for x in b[1:]:
    if x-m[-1]>=6: m.append(x)
m.append(N)
def scene(t,f):
    if t=='hook' and f<200: return 'S1 hook'
    if t=='s2': return 'S2'
    if t=='jump': return 'S2>3 jump'
    if t[:2] in ('01','02','03','04','05'): return 'S3'
    if t.startswith('s4'): return 'S4'
    if t.startswith('s5'): return 'S5'
    if t in('hook','v7c-as-built'): return 'S6'
    if t=='-' : return 'gap'
    return 'S'+t[1:].split('-')[0]
shots=[]
for a,e in zip(m[:-1],m[1:]):
    L=e-a; lo=a+int(L*0.2); hi=max(lo+1,e-int(L*0.2))
    seg=r[lo:hi]; k=lambda key: float(np.median([x[key] for x in seg]))
    t=tag((a+e)//2)
    shots.append(dict(fa=a,fe=e,t0=a/30,t1=e/30,tag=t,scene=scene(t,a),mid=(a+e)//2,
      **{('ca' if key=='a' else 'cb' if key=='b' else key):k(key) for key in ('mean','p1','p5','p50','p95','p99','std','sat','a','b','r','g','bl')}))
for i,s in enumerate(shots): s['id']=f"{i:02d}-{s['tag']}"
json.dump(shots,open('shots.json','w'),indent=0)
print(f"{'id':16}{'scene':10}{'t0':>6}{'t1':>7}{'mean':>6}{'p5':>5}{'p95':>5}{'spr':>5}{'std':>5}{'p1':>5}{'p99':>5}{'sat':>5}{'a':>6}{'b':>6}")
for s in shots:
    print(f"{s['id']:16}{s['scene']:10}{s['t0']:6.2f}{s['t1']:7.2f}{s['mean']:6.0f}{s['p5']:5.0f}{s['p95']:5.0f}{s['p95']-s['p5']:5.0f}{s['std']:5.0f}{s['p1']:5.0f}{s['p99']:5.0f}{s['sat']:5.0f}{s['ca']:6.1f}{s['cb']:6.1f}")
