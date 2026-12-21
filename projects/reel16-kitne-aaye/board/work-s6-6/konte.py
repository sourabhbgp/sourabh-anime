"""konte.py: the cut S6-6 into board/konte.json (read fresh, tmp + rename). Run from the reel folder."""
import json,os
K='board/konte.json'; raw=open(K).read(); d=json.loads(raw); L=d['cuts']; assert json.dumps(d,ensure_ascii=False,indent=1).strip()==raw.strip(),'format'; assert not any(c['id']=='S6-6' for c in L)
P=[('01','Papa, down to the knees','For the sharp pull back out of his last face. Grey ground; colour goes to black and white in code.'),
('02','Papa whole, standing','0.00 to 2.75. Arms hang, eyes on the same point.'),
('03','His knees give way','2.80 to 3.20. The three drawings: buckled, lower, half way. Feet stay where they are.'),
('04','Just before the tile','3.33. Knees still in the air, on his toes.'),
('05','Down on his knees','3.40 the knees touch, from 3.53 settled. He stays so.'),
('06','The last picture','9.00. Black and white, small in the lit doorway, the ball by his feet. The film ends on it.')]
new={'id':'S6-6','secs':9.0,'panels':[{'img':f'frames/S6-6-{s}.png','name':n,'note':w+' Spec: S6-R5-BRIEF.md, update.'} for s,n,w in P]}
at=1+max(i for i,c in enumerate(L) if c['id'].startswith('S6-')); L.insert(at,new); assert open(K).read()==raw,'changed, run again'
t='board/.konte.s66.tmp'; open(t,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(t,K); print([c['id'] for c in L][-7:])
