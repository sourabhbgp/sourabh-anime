import json,sys,numpy as np; sys.path.insert(0,'projects/reel17-website/board/work/him')
import preview as P; from PIL import Image
J=P.J; T=json.load(open('projects/reel17-website/audio/timing-r2.json')); bad=[]
import os
miss={l['file'] for j in J for l in j['layers'] if not os.path.exists(P.H+l['file'])}; print('frames',len(J),[j['f'] for j in J]==list(range(684)),'missing files',miss)
op=[j['f'] for j in J if j['mouth'] and any(p['start']+.07<j['f']/30<p['end']-.07 for p in T['pauses'])]; print('mouth open inside a pause:',op)
# longest hold of one mouth shape while open
r=m=0
for a,b in zip(J,J[1:]): r=r+1 if a['mouth'] and a['mouth']==b['mouth'] else 0; m=max(m,r+1)
print('longest open shape, frames:',m)
seen=set(); worst=(0,None); gap=[]
for f in range(118,684):
    j=J[f]; c=P.stack(tuple((l['file'],l['x'],l['y']) for l in j['layers'])); h=j['him']; k=(j['layers'][0]['file'],j['layers'][0]['x'],h['x'],h['scale'])
    a=c.getchannel('A'); right=(1080-h['pivot'][0])*h['scale']+h['pivot'][0]+h['x']
    if right<1079.99: gap.append(f)
    if 319<=f<654:
        z=j['room_push']; box=[32.1*z,730+(655.3-730)*z,485.5*z,730+(902.1-730)*z]; inv=lambda x,y:((x-h['x']-h['pivot'][0])/h['scale']+h['pivot'][0],(y-h['pivot'][1])/h['scale']+h['pivot'][1])
        b=[round(v) for v in (*inv(box[0],box[1]),*inv(box[2],box[3]))]; s=np.asarray(a.crop(b))>128; w=int(s.sum(1).max())
        key=j['pose']; seen.add(key)
        P.__dict__.setdefault('W',{}); P.W[key]=max(P.W.get(key,0),w)
print('frames with a gap at the right edge:',gap[:5],len(gap)); print('widest cover of the big screen, px, by pose:',P.W)
