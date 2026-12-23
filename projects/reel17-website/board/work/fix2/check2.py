import json,sys,os; B='projects/reel17-website/board/work/'; sys.path.insert(0,B+'him'); import preview as P
from PIL import Image; import numpy as np; from multiprocessing import Pool
o=json.load(open(B+'fix2/frames-round1.json')); n=json.load(open(B+'him/frames.json')); ch=[a['f'] for a,b in zip(o['frames'],n['frames']) if a['layers']!=b['layers'] or a['him']!=b['him'] or a['room_push']!=b['room_push']]
r=[];
for f in ch:
    if r and r[-1][1]==f-1: r[-1][1]=f
    else: r.append([f,f])
print('frames changed:',r); print('format lines kept:',n['format'][:len(o['format'])]==o['format'],'status',n['status'],len(n['frames']))
T=json.load(open('projects/reel17-website/audio/timing-r2.json')); print('open in a pause:',[j['f'] for j in n['frames'] if j['mouth'] and any(p['start']+.07<j['f']/30<p['end']-.07 for p in T['pauses'])])
print('missing:',[l['file'] for j in n['frames'] for l in j['layers'] if not os.path.exists(B+'him/'+l['file'])][:3])
def e(f):
    j=n['frames'][f]; c=P.stack(tuple((l['file'],l['x'],l['y']) for l in j['layers'])); a=np.asarray(c).astype(int); g=(a[...,1]-np.maximum(a[...,0],a[...,2])>25)&(a[...,3]>60); return f,int(g.sum())
if __name__=='__main__':
    with Pool(4) as p: print('green px, one frame per new pose:',p.map(e,(118,120,122,124,126,127,128,130,133,136,148,238,250,310,315,319,593,650,654,656,658)))
