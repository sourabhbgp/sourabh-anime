import json,os,shutil
B='board/'; K=json.load(open(B+'konte.json')); C=K['cuts']; D='video/s1/workR2/final/'
new={'S1-00':[('S1-00','Same table, 100 days earlier','Evening, the table is empty. Text is added in code.'),('S1-00b','His paper lands on the table','His hand holds the test sheet. The red 82 is added in code (see preview/S1-00b.png).')],
 'S1-03':[('S1-03b','A small smile, for them','Same head as S1-03. He looks up at them, lips closed.')],'S1-04':[('S1-04b','Glad of her, still hurt','Same picture, new face: no grin.')],
 'S1-05':[('S1-05b','He still holds the bat','First moment: his hands round the blade, small smile, eyes up.')],
 'S1-05h':[('S1-05h-A','His hands are empty','Still curved round a bat that is gone.'),('S1-05h-B','They close on nothing','Same body, fingers closed, hands lower.')],
 'S1-07':[('S1-07a','Kisi ko dena mat','While he speaks: light smile for Papa, sad eyes.'),('S1-07b','The smile goes','Papa cannot see his face now.')]}
P=lambda t:dict(img=f'frames/{t[0]}.png',name=t[1],note=t[2]+' Spec: director/PLAN-S1-R2.md')
ids=[c['id'] for c in C]; have={p['img'] for c in C for p in c['panels']}
if 'S1-00' not in ids: C.insert(ids.index('S1-01'),dict(id='S1-00',secs=2.6,panels=[])); ids=[c['id'] for c in C]
if 'S1-05h' not in ids: C.insert(ids.index('S1-05')+1,dict(id='S1-05h',secs=2.0,panels=[]))
for c in C:
    for t in new.get(c['id'],[]):
        if f'frames/{t[0]}.png' not in have: c['panels'].append(P(t))
json.dump(K,open(B+'.konte.tmp','w'),indent=1,ensure_ascii=False); os.rename(B+'.konte.tmp',B+'konte.json')
for v in new.values():
    for i,n,t in v:
        src=D+{'S1-05h-A':'S1-05h','S1-05h-B':'S1-05h2'}.get(i,i)+'.png'; assert not os.path.exists(B+f'frames/{i}.png'),i
        json.dump(dict(by='art-s1-r2',note=t,source='Codex image_gen + code'),open(B+f'frames/{i}.json','w')); shutil.copy(src,B+f'frames/.{i}.tmp.png'); os.rename(B+f'frames/.{i}.tmp.png',B+f'frames/{i}.png')
