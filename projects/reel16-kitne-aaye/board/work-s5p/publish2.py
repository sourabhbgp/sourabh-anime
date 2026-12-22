import json, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
F='../frames/'; SP=' Spec: director/PLAN-S5-PUSH.md, change of 2026-12-22.'
N={'4-3b':('p4-3b','She is half standing','Between 4-3 and 4-4. Off the floor, knees bent, ball in her left hand.'),'5-0':('p5-0','The open hand above the grain','Just before 5-1b. Only the left hand and forearm differ.'),
'5-1b':('p5-1b','The last grains. The only rice picture','7.70. 5-1 with the bowl nearly empty, less rice, grains on the rim.'),'5-1e':('p5-1e2','His eyes go to the door','9.50. 5-1b with only his eyes lifted.')}
for n in N: assert not os.path.exists(F+f'S5-push-{n}.png')
def up(n): Image.open(N[n][0]+'.png').convert('RGB').resize((1882,3344),Image.LANCZOS).save(f't2x-{n}.png')
with ThreadPoolExecutor(3) as e: list(e.map(up,N))
raw=open('../konte.json').read(); k=json.loads(raw); b='konte-before-2.json'; assert not os.path.exists(b); open(b,'w').write(raw)
c=next(c for c in k['cuts'] if c['id']=='S5-push'); old={p['img'].split('push-')[1][:-4]:p for p in c['panels']}
for n,(f,a,t) in N.items(): old[n]={"img":f"frames/S5-push-{n}.png","name":a,"note":t+SP}
for n,w in(('5-1','replaced by 5-1b (new plate)'),('5-2','arm looks too long'),('5-3','arm looks too long')): old[n]['name']='OUT, not used: '+old[n]['name']; old[n]['note']='OUT 2026-12-22 (orchestrator): '+w+'. '+old[n]['note']
order=['2-1','2-2','2-3','4-1','4-2','4-3','4-3b','4-4','4-4b','4-5','4-6','4-7','4-9','5-0','5-1b','5-1e','5-1','5-2','5-3']; assert sorted(order)==sorted(old); c['panels']=[old[n] for n in order]
open('../.konte.s5p.tmp','w').write(json.dumps(k,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); assert open('../konte.json').read()==raw; os.replace('../.konte.s5p.tmp','../konte.json')
for n in N: os.replace(f't2x-{n}.png',F+f'S5-push-{n}.png')
m='../FRAMES-S5-PUSH.md'; t=open(m).read(); new='''# in-betweens
2026-12-22, round 2. In Studio, same group, to review (`frames/`). 3 image calls, one try each.
- `S5-push-4-3b.png`: between 4-3 and 4-4, she is half standing, ball in her left hand, back half to us.
- `S5-push-5-0.png`: just before 5-1b, fingertips open above the grain. Body, sleeve and plate are the pixels of 5-1b.
- `S5-push-5-1b.png`: **the only rice picture.** Bowl nearly empty, yellow smear, smaller loose heap, four grains on the rim. Only the plate differs from 5-1.
- `S5-push-5-1e.png`: 5-1b with only his eyes lifted to the door.
**OUT** (marked in Studio, files kept): 5-1 (old plate), 5-2, 5-3 (arm too long). The notes below on 5-2 and 5-3 no longer count; `preview/s5-push.png` still shows them.
**Weak:** in 5-0 the whole forearm lies up to 11 px further right than in 5-1b (1x), and the grain about 11 px left of where he pinches it: one short step, not a dissolve. The hand is about 1 to 2 cm above the tile. 4-3b to 4-4: her head still moves left and up.
**Checked:** hands, feet, eyes at full size; what changes, measured. **Not checked:** motion, any fresh viewer. Scripts: `work-s5p/comp_r2.py`; 1x: `p4-3b`, `p5-0`, `p5-1b`, `p5-1e2`.

'''
open(m+'.tmp','w').write(new+t); os.replace(m+'.tmp',m)
