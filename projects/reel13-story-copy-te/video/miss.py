"""Worst runs left: lips closed while the voice is loud (not on m b p), mouth open while silent. Frames, per shot."""
import json, numpy as np, te, chart
from lines import LINES
x=chart.load(); e=chart.env(x); ph=json.load(open(te.VIDEO/'phones.json')); ch=json.load(open(te.VIDEO/'charts.json'))
def longest(b):
    best=(0,None); s=None
    for f,v in b+[(None,False)]:
        if v: s=s or [f,0]; s[1]+=1
        else:
            if s and s[1]>best[0]: best=(s[1],s[0])
            s=None
    return best
for shot in te.SHOTS:
    lns=[l for l in LINES if l['shot']==shot]; c=[];o=[]
    for l in lns:
        loud=max(np.percentile(e[int(a*100):int(b*100)],92) for a,b,_ in l['ph'])
        f0,f1=l['region']
        for f in range(f0,f1):
            s=ch[shot].get(str(f)); 
            if s is None: c.append((f,False)); o.append((f,False)); continue
            lv=e[int(f/30*100):int((f+1)/30*100)+1]; m=np.max(lv)-loud; md=np.median(lv)-loud
            near=any(sn in chart.LIPS and p<(f+2)/30 and q>(f-1)/30 for p,q,sn in ph[l['id']])
            c.append((f,s=='C' and md>-20 and not near))
            o.append((f,s in 'SEAO' and m<-34))
    print(shot,'closed while loud',longest(c),'| open in silence',longest(o))
