"""put_frames.py [--dry]: film2x/<slot>.png -> frames/ (tmp + rename, never over an approved one) and the cuts S6-2, S6-3 in konte.json (read fresh, written once, only these two)."""
import json, os, shutil, sys; from stills import STILLS, SEC
B=os.path.abspath('..'); K=B+'/konte.json'; dry='--dry' in sys.argv; st=json.load(open(B+'/studio/status.json'))['frames']
assert not (os.path.exists(B+'/studio/hold.json') and json.load(open(B+'/studio/hold.json')).get('hold')),'HELD'
miss=[s for s,*_ in STILLS if not os.path.exists(f'film2x/{s}.png')]; assert not miss,miss
for s,*_ in STILLS: assert st.get(s,{}).get('status')!='approved','approved already: '+s
raw=open(K).read(); d=json.loads(raw); assert json.dumps(d,ensure_ascii=False,indent=1).strip()==raw.strip(),'format'
L=d['cuts']; new=[{'id':c,'secs':SEC[c],'panels':[{'img':f'frames/{s}.png','name':n,'note':f'{t:.2f}. {w} Spec: director/PLAN-S6-S8-R2.md, DECISIONS-S6-S8.md points 2 and 3.'} for s,t,n,w in STILLS if s[:4]==c]} for c in SEC]
keep=[c for c in L if c.get('id') not in SEC]; ids=[c.get('id','') for c in keep]; at=1+max([i for i,x in enumerate(ids) if x.startswith('S6-1')] or [i for i,x in enumerate(ids) if x.startswith('S5-')]); L[:]=keep[:at]+new+keep[at:]
print([c['id'] for c in L][-12:],{c['id']:len(c['panels']) for c in new})
if not dry:
    for s,*_ in STILLS:
        json.dump({'by':'r16-pass','note':'scene 6 round 1','source':'Codex image_gen, assembled in board/work-s6b'},open(f'{B}/frames/{s}.json','w')); t=f'{B}/frames/.{s}.tmp.png'; shutil.copyfile(f'film2x/{s}.png',t); os.replace(t,f'{B}/frames/{s}.png')
    assert open(K).read()==raw,'konte.json changed meanwhile: run again'; t=B+'/.konte.s6b.tmp'; open(t,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(t,K); print('written',len(STILLS))
