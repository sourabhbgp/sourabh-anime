import json, os, shutil
from PIL import Image
S={2:'f2-r4.png',4:'f4-r4w.png',5:'f5-final-r2.png'}
for n in (2,4,5):
    o=f'S0-push-{n}-v1.png'; assert not os.path.exists(o); shutil.copy2(f'../frames/S0-push-{n}.png',o)
assert not os.path.exists('konte-before-r4.json'); shutil.copy2('../konte.json','konte-before-r4.json')
for n,f in S.items():
    Image.open(f).convert('RGB').resize((1882,3344),Image.LANCZOS).save('../frames/.push.tmp.png'); os.replace('../frames/.push.tmp.png',f'../frames/S0-push-{n}.png')
raw=open('../konte.json').read(); k=json.loads(raw); c=next(c for c in k['cuts'] if c['id']=='S0-push')
c['panels']=[p for p in c['panels'] if p['img']!='frames/S0-push-3.png']
for p in c['panels']:
    if p['img'].endswith('-2.png'): p['name']='2. The push'; p['note']='"Jao yahan se!" He stays seated, worn out, his hand in his hair, face down and away; one firm arm, open palm on her upper arm. She stumbles back a step; the plate tips. Spec: ART-HOOK-PUSH-MIDDLE-BRIEF.md.'
    if p['img'].endswith('-4.png'): p['note']='Camera on the floor. She sits a step from the desk, both hands on the tiles, face hurt; the plate upside down, the food near it, the ball. Spec: ART-HOOK-PUSH-MIDDLE-BRIEF.md.'
l=raw.split('\n')[1]; ind=len(l)-len(l.lstrip())
open('../konte.tmp','w').write(json.dumps(k,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else '')); os.replace('../konte.tmp','../konte.json')
w,h,g=420,746,10; R=Image.new('RGB',(5*w+6*g,h+2*g),'white')
for i,f in enumerate(['f1-a.png','f2-r4.png','f4-r4w.png','f5-final-r2.png','f6-b.png']): R.paste(Image.open(f).convert('RGB').resize((w,h),3),(g+i*(w+g),g))
assert not os.path.exists('../preview/hook-push-final-r4.png'); R.save('../preview/hook-push-final-r4.png')
m='../FRAMES-HOOK-PUSH-FINAL.md'; old=open(m).read()
new='''# r4, the middle strength (replaces r2 and r3), 2026-12-21
Studio: S0-push-1, 2, 4, 5, 6; new and to review: 2, 4, 5. 3 is off the board (file kept). Row: `preview/hook-push-final-r4.png`. Old 2, 4, 5: `work-hook-push/S0-push-N-v1.png`.
**Weak first:** 2 may now be a little soft: she leans the same way as in 1 and both heels are up, so the build and the sound must give the shove its snap. 4 stands further from the desk than 2 shows her, and has no hand on the elbow.
**2:** seated, hand gripping his hair, face down and away, brows up, dark rings, no teeth; palm on her upper arm, clear of the neck. Two calls used of three. The other version (eyes shut, hand on the book, `m2-a.png`) is out: her hand has six digits.
**4** = h4-a, far rice and dal taken off in code, tile lines mended, girl untouched. **5:** yellow sliver gone. In code too: his brown eye in 2 (it came gold), wall blue of 2 and 4 set to picture 1. Hands, feet and eyes of 2 and 4 checked at full size: right.
**OPEN:** the test question to a fresh viewer is NOT asked (I may start no agent). No 2a or 2b is on the board; both r3 batches were stopped, drafts stay in `work-hook-push/`.

'''
open(m+'.tmp','w').write(new+old); os.replace(m+'.tmp',m)
