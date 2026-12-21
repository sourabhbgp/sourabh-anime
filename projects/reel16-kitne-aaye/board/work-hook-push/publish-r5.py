import json, os, shutil
from PIL import Image
for n,v in ((4,2),(6,1)):
    o=f'S0-push-{n}-v{v}.png'; assert not os.path.exists(o); shutil.copy2(f'../frames/S0-push-{n}.png',o)
assert not os.path.exists('konte-before-r5.json') and not os.path.exists('../frames/S0-push-2c.png'); shutil.copy2('../konte.json','konte-before-r5.json')
raw=open('../konte.json').read(); k=json.loads(raw); c=next(c for c in k['cuts'] if c['id']=='S0-push'); P=c['panels']
P.insert([p['img'] for p in P].index('frames/S0-push-2.png')+1,{"img":"frames/S0-push-2c.png","name":"2c. She grabs the plate","note":"A moment later, same camera. Falling back she grabs for a hold and pulls the plate off the corner by its rim; his arm is already sinking, his face as in 2. Spec: ART-HOOK-PUSH-R5-BRIEF.md."})
l=raw.split('\n')[1]; ind=len(l)-len(l.lstrip())
for n,f in {'2c':'f2c-r5.png','4':'f4-r5.png','6':'f6-r5.png'}.items():
    Image.open(f).convert('RGB').resize((1882,3344),Image.LANCZOS).save('../frames/.push.tmp.png'); os.replace('../frames/.push.tmp.png',f'../frames/S0-push-{n}.png')
open('../konte.tmp','w').write(json.dumps(k,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else '')); os.replace('../konte.tmp','../konte.json')
w,h,g=420,746,10; F=['f1-a.png','f2-r4.png','f2c-r5.png','f4-r5.png','f5-final-r2.png','f6-r5.png']; R=Image.new('RGB',(6*w+7*g,h+2*g),'white')
for i,f in enumerate(F): R.paste(Image.open(f).convert('RGB').resize((w,h),3),(g+i*(w+g),g))
assert not os.path.exists('../preview/hook-push-final-r5.png'); R.save('../preview/hook-push-final-r5.png')
m='../FRAMES-HOOK-PUSH-FINAL.md'; old=open(m).read()
new='''# r5, small repairs after three fresh viewers, 2026-12-21
Studio, to review: S0-push-2c (new), 4 and 6 (new versions); 2 not touched. Row: `preview/hook-push-final-r5.png`. Old: `work-hook-push/S0-push-4-v2.png`, `S0-push-6-v1.png`.
**Weak first:** in 2 the plate already tips and food falls BEFORE she grabs it in 2c, so the cause comes late. Better: 2 with the plate still standing as in 1 (only the plate changes). Not done, not ordered.
**2c:** four fingers hooked over the rim, thumb hidden behind it; his arm bent and sinking, touching nothing; his head, hair and raised arm are the pixels of 2. **4:** drawn new: a child of eight, dots and one-panel door as in 1. **6:** the open door leaf painted in code behind him; only wall pixels changed.
Hands, feet and eyes of 2c and 4 checked at full size: right. No fresh viewer has seen r5; no motion checked.

'''
open(m+'.tmp','w').write(new+old); os.replace(m+'.tmp',m)
