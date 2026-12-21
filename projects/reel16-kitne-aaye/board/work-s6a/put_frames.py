"""put_frames.py [--dry]: film2x/<slot>.png -> frames/ (tmp + rename, never over an approved one) and the cut S6-1 in konte.json (read fresh, written once, only S6-1)."""
import json,os,shutil,sys; from film import STILLS
B=os.path.abspath('..'); K=B+'/konte.json'; dry='--dry' in sys.argv; st=json.load(open(B+'/studio/status.json'))['frames']
for s,*_ in STILLS: assert os.path.exists(f'film2x/{s}.png'),s; assert st.get(s,{}).get('status')!='approved','approved already: '+s
for s,n,a,name,w in STILLS:
    if dry: break
    json.dump({'by':'r16-bed','note':w,'source':'Codex image_gen, composited'},open(f'{B}/frames/{s}.json','w')); t=f'{B}/frames/.{s}.tmp.png'; shutil.copyfile(f'film2x/{s}.png',t); os.replace(t,f'{B}/frames/{s}.png')
tm=lambda a:a if isinstance(a,str) else f'{a:.2f}'
new={'id':'S6-1','secs':9.2,'panels':[{'img':f'frames/{s}.png','name':n,'note':f'{tm(a)}. {w} Spec: director/PLAN-S6-S8-R2.md.'} for s,_,a,n,w in STILLS]}
raw=open(K).read(); d=json.loads(raw); assert json.dumps(d,ensure_ascii=False,indent=1).strip()==raw.strip(),'format'
L=[c for c in d['cuts'] if c['id']!='S6-1']; at=1+max(i for i,c in enumerate(L) if c['id'].startswith('S5-')); L.insert(at,new); d['cuts']=L; print([c['id'] for c in L][-6:],len(new['panels']))
if not dry:
    t=B+'/.konte.s6a.tmp'; open(t,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); assert open(K).read()==raw,'konte.json changed meanwhile: run again'; os.replace(t,K); print('written')
