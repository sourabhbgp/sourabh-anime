"""S6-5 stills into Studio: konte cut read fresh, frames by tmp + rename. No verdicts. Run from the reel folder; --konte (cut only) or --frames."""
import json,os,shutil,sys; B='board'; K=B+'/konte.json'; O='video/s6floor/work/'
P=[('S6-5-01','The passage floor, nobody','No people. Behind everything; never seen alone.'),('S6-5-02','His feet, toes pressed','0.00 to the cut. They never move; from 1.40 only the hems tremble (code).'),('S6-5-03','The ball at rest','2.33 to 2.60. The ball is code: it lands at 0.20, 0.83, 1.30, 1.63, 1.87 and rolls out.')]
if '--konte' in sys.argv:
    raw=open(K).read(); d=json.loads(raw); assert json.dumps(d,ensure_ascii=False,indent=1).strip()==raw.strip(),'format'; L=d['cuts']; assert not any(c['id']=='S6-5' for c in L)
    new={'id':'S6-5','secs':2.6,'panels':[{'img':f'frames/{s}.png','name':n,'note':w+' Spec: director/PLAN-DOOR.md.'} for s,n,w in P]}
    at=1+max(i for i,c in enumerate(L) if c['id'].startswith(('S6-1','S6-2','S6-3','S6-4'))); L.insert(at,new); assert open(K).read()==raw,'changed, run again'
    t=B+'/.konte.s65.tmp'; open(t,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(t,K); print([c['id'] for c in L][-10:])
else:
    h=B+'/studio/hold.json'; assert not (os.path.exists(h) and json.load(open(h)).get('hold')),'HELD'
    for s,n,w in P:
        assert not os.path.exists(f'{B}/frames/{s}.png'),s; json.dump({'by':'r16-floor','note':n,'source':'Codex image_gen, floor colour and ball in code (video/s6floor)'},open(f'{B}/frames/{s}.json','w')); shutil.copyfile(O+s+'.png',f'{B}/frames/.{s}.tmp.png'); os.replace(f'{B}/frames/.{s}.tmp.png',f'{B}/frames/{s}.png'); print('put',s)
