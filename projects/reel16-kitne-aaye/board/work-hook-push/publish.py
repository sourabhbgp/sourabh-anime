import json, os
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=[('f1-a.png','1. Her pull','0.0 to 1.2. "Bhaiya, chalo na, ek over!" She leans back with her weight; four fingers and the thumb round his sleeve.'),
('f2-f.png','2. The fling','1.2 to 1.7. "Jao yahan se!" Eyes on the book; his elbow takes the plate, the back of his hand sweeps out, nothing touches her.'),
('f3-d.png','3. The fall','Only her, in the air. The plate goes down at the desk.'),
('f4-h.png','4. Landed','1.7 to 2.3. Camera on the floor. She sits, one hand behind her; the plate on its edge, the food, the ball.'),
('f5-final.png','5. Her face','2.3 to 3.3. Hurt, eyes full, lip pushed up. No tear falls.'),
('f6-b.png','6. His hand, his face','3.3 to 4.8. His own left hand, horror at himself. No word.')]
k=json.load(open('../konte.json'))
if not any(c['id']=='S0-push' for c in k['cuts']):
    i=[c['id'] for c in k['cuts']].index('H2')+1
    k['cuts'].insert(i,{"id":"S0-push","scene":"Hook: the push","secs":4.8,"panels":[{"img":f"frames/S0-push-{n}.png","name":t,"note":s+" Spec: ART-HOOK-PUSH-FINAL-BRIEF.md."} for n,(f,t,s) in enumerate(P,1)]})
    raw=open('../konte.json').read(); ind=len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip())
    open('../konte.tmp','w').write(json.dumps(k,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else '')); os.replace('../konte.tmp','../konte.json')
ims=[]
for n,(f,_,_) in enumerate(P,1):
    im=Image.open(f).convert('RGB'); im=im.resize((941,1672),3) if im.size!=(941,1672) else im
    ims.append(im); o=f'../frames/S0-push-{n}.png'; assert not os.path.exists(o),o
    im.resize((1882,3344),Image.LANCZOS).save('../frames/.push.tmp.png'); os.replace('../frames/.push.tmp.png',o)
w,h,g=420,746,10
R=Image.new('RGB',(6*w+7*g,h+2*g),'white')
for n,im in enumerate(ims): R.paste(im.resize((w,h),3),(g+n*(w+g),g))
R.save('../preview/hook-push-final.png')
a=ims[0]; c=[a.crop((400,660,680,860)).resize((1120,800),3),a.crop((790,610,941,860)).resize((483,800),3)]
H=Image.new('RGB',(1120+483+30,820),'white'); H.paste(c[0],(10,10)); H.paste(c[1],(1140,10)); H.save('../preview/hook-push-1-hands.png')
