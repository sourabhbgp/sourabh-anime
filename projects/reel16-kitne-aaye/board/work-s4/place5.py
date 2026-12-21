"""Round 2 (check of the stills + Sourabh's simpler scene 4): 8 changed stills as new versions, 7 slots out of konte.json."""
import json,os,sys,cv2,numpy as np
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'); sys.path.insert(0,'work-s4')
from notes import N
CH=['S4-1d','S4-3c','S4-3d','S4-3e','S4-4a','S4-5c','S4-5d','S4-5e']; OUT={'S4-1i','S4-2a','S4-2b','S4-2c','S4-4i','S4-5a','S4-5b'}; MINE=('S4-1','S4-2','S4-3','S4-4','S4-5'); BASE={'S4-1':'S4-1a','S4-2':'S4-2f','S4-3':'S4-3a','S4-4':'S4-4f','S4-5':'S4-5c'}
SP='Spec: director/PLAN-S4-R2.md and the last S4 entry of DECISIONS-S3-S5.md, times from sound/s4/cues-s4-r3.json. 1x stills work-s4/out/film/, layers work-s4/layers/r2/.'
FIX={'S4-1d':'New: needle and wrist whole.','S4-3c':'New: clean fringe.','S4-3d':'New: the tired eyes of (c), clean fringe.','S4-3e':'New: the tired eyes of (c), clean fringe.','S4-4a':'New: left eye brown, curtain clean.','S4-5c':'New: some evening gold back in the window.','S4-5d':'New: window as (c).','S4-5e':'New: window as (c), her neck and chain repaired.'}
T={'S4-1h':'4.30 to 4.90, held to the straight cut. Only his brows ease.','S4-2d':'4.90 to 6.17. Opens the shot on the cushion sound: already resting on her arm, shoulders still up.','S4-3c':'7.57 to 8.04, short breath in: chest and collar rise (dissolve 4 f from a), lips part.','S4-3d':'8.04 to 9.50, over "Result aaya, beta?" (8.05 to 9.20, off picture). Same tired eyes as (c); the chest goes back at 9.20.','S4-4h':'13.90 to 15.13, held to the straight cut. Only his eyes, brows and mouth; dry eyes.','S4-5c':'15.13 to 16.45. Opens the shot on the cushion sound: he has gone, the seat beside her is empty. Locked base of this shot; hands still from 16.10.','S4-5d':'Swapped on the ticks 15.31 and 15.76. Only her hands and needle tips.'}
NM={'S4-1h':'Brows ease, held','S4-2d':'Already resting on her arm','S4-3d':'Her question: he stops, lips still apart','S4-4h':'The face she does not see, held','S4-5c':'She knits beside the empty seat'}
note=lambda k:' '.join(x for x in (T.get(k,N[k]),FIX.get(k,''),SP) if x)
FILM=[k for k in sorted(N) if k not in OUT]; rd=lambda p:cv2.imread(p)
os.makedirs('work-s4/out/film',exist_ok=True); os.makedirs('work-s4/layers/r2',exist_ok=True)
one={k:rd(f'work-s4/out/{"r2-changed" if k in CH else "final"}/{k}.png') for k in FILM}
for k in FILM:
    cv2.imwrite(f'work-s4/out/film/{k}.png',one[k]); b=BASE[k[:4]]
    if k!=b: d=(np.abs(one[k].astype(int)-one[b].astype(int)).max(2)>0); cv2.imwrite(f'work-s4/layers/r2/{k}.png',np.dstack([one[k],d.astype(np.uint8)*255]))
for k in CH:
    a=rd(f'work-s4/out/x4-r2/{k}.png'); assert a is not None and a.shape==(6688,3764,3),k; cv2.imwrite(f'work-s4/out/x2-r2/{k}.png',cv2.resize(a,(1882,3344),interpolation=cv2.INTER_AREA))
two={k:rd(f'work-s4/out/{"x2-r2" if k in CH else "x2"}/{k}.png').astype(np.int16) for k in FILM}; W=[]
for k in FILM:
    b=BASE[k[:4]]
    if k==b: continue
    m=cv2.dilate((np.abs(one[k].astype(int)-one[b].astype(int)).max(2)>0).astype(np.uint8),np.ones((41,41),np.uint8)); m=cv2.resize(m,(1882,3344),interpolation=cv2.INTER_NEAREST); W.append((int((np.abs(two[k]-two[b]).max(2)*(m==0)).max()),k))
print(len(FILM),'in the film; worst change in locked areas at 2x:',max(W))
if '--place' in sys.argv:
    assert max(W)[0]<=3
    for k in CH:
        json.dump({'by':'s4-art','note':note(k),'source':f'work-s4/out/x2-r2/{k}.png'},open(f'frames/{k}.json','w'),ensure_ascii=False); t=f'frames/.{k}.tmp.png'; open(t,'wb').write(open(f'work-s4/out/x2-r2/{k}.png','rb').read()); os.replace(t,f'frames/{k}.png')
    raw=open('konte.json',encoding='utf-8').read(); kj=json.loads(raw); rest=lambda: json.dumps([c for c in kj['cuts'] if c['id'] not in MINE]); b4=rest()
    for c in kj['cuts']:
        if c['id'] not in MINE: continue
        c['panels']=[p for p in c['panels'] if os.path.basename(p['img'])[:-4] not in OUT]
        for p in c['panels']:
            k=os.path.basename(p['img'])[:-4]; p['note']=note(k); p['name']=NM.get(k,p['name'])
        c['secs']={'S4-4':3.73,'S4-5':2.37}.get(c['id'],c['secs'])
    assert b4==rest(); assert sum(len(c['panels']) for c in kj['cuts'] if c['id'] in MINE)==37
    open('.konte.s4.tmp','w',encoding='utf-8').write(json.dumps(kj,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace('.konte.s4.tmp','konte.json'); print('konte written')
