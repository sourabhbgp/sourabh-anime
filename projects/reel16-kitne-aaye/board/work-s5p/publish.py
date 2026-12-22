import json, os, shutil
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
F='../frames/'; SP=' Spec: director/PLAN-S5-PUSH.md.'
P=[('2-1','NEW 1. The word is out, pain','2.30. Closer than the push; her place is empty. Mouth still open.'),('2-2','Mouth shut','2.40. Only the mouth.'),('2-3','He hears it','2.55. Only eyes, brows and mouth. Eyes on the page, he does not turn.'),
('4-1','NEW 2. She is on the floor, his eyes down','4.50. S5-1b-1 with the desk bare, the food on the floor.'),('4-2','His eyes come up, to nobody','4.90. S5-1b-2.'),('4-3','NEW 3. She gets up by herself','5.20.'),
('4-4','She stands, turned away','5.40. S5-1b-4; ball in the green of the hook.'),('4-4b','She goes','S5-1b-4b; ball in the green of the hook.'),('4-5','Out of the door','S5-1b-5; ball in the green of the hook.'),('4-6','The empty door','6.30. S5-1b-6.'),('4-7','Shoulders sink','S5-1b-7.'),('4-9','Eyes closed','7.30. S5-1b-9.'),
('5-1','NEW 4. The last grains','7.70. On his knees, the plate nearly full again.'),('5-2','NEW 5. The hand over the plate','8.90. Only the left arm and hand.'),('5-3','His eyes go to the door','9.50. Only the eyes.')]
raw=open('../konte.json').read(); k=json.loads(raw); assert not any(c['id']=='S5-push' for c in k['cuts'])
for n,*_ in P: assert not os.path.exists(F+f'S5-push-{n}.png')
def up(n): Image.open(f'p{n}.png').convert('RGB').resize((1882,3344),Image.LANCZOS).save(f't2x-{n}.png')
with ThreadPoolExecutor(3) as e: list(e.map(up,[p[0] for p in P]))
raw=open('../konte.json').read(); k=json.loads(raw); b='konte-before.json'; assert not os.path.exists(b); open(b,'w').write(raw)
at=[c['id'] for c in k['cuts']].index('S5-1a')
k['cuts'].insert(at,{"id":"S5-push","scene":"Scene 5: the push","secs":7.9,"panels":[{"img":f"frames/S5-push-{n}.png","name":a,"note":t+SP} for n,a,t in P]})
open('../.konte.s5p.tmp','w').write(json.dumps(k,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); assert open('../konte.json').read()==raw; os.replace('../.konte.s5p.tmp','../konte.json')
for n,*_ in P: os.replace(f't2x-{n}.png',F+f'S5-push-{n}.png')
R=['S0-push-1','S0-push-2','p2-1','p2-3','S0-push-6','p4-2','p4-3','p4-4','p4-5','p4-9','p5-1','p5-2','p5-3','S5-2-1','S5-3-01']; w,h,g=192,341,7
W=Image.new('RGB',(8*w+9*g,2*(h+18)+3*g),'white'); d=ImageDraw.Draw(W)
for i,r in enumerate(R):
    x,y=g+i%8*(w+g),g+i//8*(h+18+g); W.paste(Image.open((r if r[0]=='p' else F+r)+'.png').convert('RGB').resize((w,h),Image.LANCZOS),(x,y)); d.text((x+3,y+h+3),(r.replace('p','S5-push-') if r[0]=='p' else r+' (old)'),fill='black')
o='../preview/s5-push.png'; assert not os.path.exists(o); W.save(o); print(W.size)
