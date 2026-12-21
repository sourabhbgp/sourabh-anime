import json,os,sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'); sys.path.insert(0,'work-s4')
from notes import N,SPEC
rep=json.load(open('work-s4/out/info/report.json')); assert set(rep)==set(N),set(rep)^set(N)
def two(k):
    a=cv2.imread(f'work-s4/out/x4-r1/{k}.png'); assert a is not None and a.shape==(6688,3764,3),(k,None if a is None else a.shape)
    a=cv2.resize(a,(1882,3344),interpolation=cv2.INTER_AREA); cv2.imwrite(f'work-s4/out/x2/{k}.png',a); return k
with ThreadPoolExecutor(4) as p: print(len(list(p.map(two,sorted(N)))),'at 2x')
if '--place' in sys.argv:
    for k in sorted(N):
        dst=f'frames/{k}.png'; assert not os.path.exists(dst),dst
        json.dump({'by':'s4-art','note':f'{N[k]} {SPEC}','source':f'work-s4/out/x2/{k}.png'},open(f'frames/{k}.json','w'),ensure_ascii=False)
        t=f'frames/.{k}.tmp.png'; open(t,'wb').write(open(f'work-s4/out/x2/{k}.png','rb').read()); os.replace(t,dst)
    kj=json.load(open('konte.json',encoding='utf-8')); before=json.dumps([c for c in kj['cuts'] if c['id'] not in ('S4-1','S4-2','S4-3','S4-4','S4-5')])
    for c in kj['cuts']:
        if c['id'] in ('S4-1','S4-2','S4-3','S4-4','S4-5'): c['panels']=[{'img':f'frames/{k}.png','name':rep[k][0],'note':f'{N[k]} {SPEC}'} for k in sorted(N) if k[:4]==c['id']]
    assert before==json.dumps([c for c in kj['cuts'] if c['id'] not in ('S4-1','S4-2','S4-3','S4-4','S4-5')])
    raw=open('konte.json',encoding='utf-8').read(); ind=1 if '\n "' in raw else 2 if '\n  "' in raw else None
    open('.konte.s4.tmp','w',encoding='utf-8').write(json.dumps(kj,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else '')); os.replace('.konte.s4.tmp','konte.json'); print('konte written, indent',ind)
