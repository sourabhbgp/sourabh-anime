"""konte.py: the cut S6-4a into board/konte.json (read fresh, tmp + rename). Run from the reel folder."""
import json,os
K='board/konte.json'; raw=open(K).read(); d=json.loads(raw); L=d['cuts']; assert json.dumps(d,ensure_ascii=False,indent=1).strip()==raw.strip(),'format'; assert not any(c['id']=='S6-4a' for c in L)
P=[('01','Behind him, nobody','The passage in the morning, soft: white wall, green almirah, the edge of the door frame. Larger than the frame. Never seen alone.'),
('02','He looks in, happy','0.00 to 0.65. The approved first face. His LEFT arm still on the door, out of the right edge.'),
('03','The breath in','0.95 to 1.75. The mouth opens for the next word, shoulders up 3 %. All sound stops at 0.95; nothing moves but the push.'),
('04','The eyes die','1.95 to 2.35. Crinkle gone, lids flat, small highlights. The mouth still smiles.'),
('05','The smile dies in place','About 2.60. Corners without lift, jaw hanging; eyes still as before.'),
('06','The smile is gone','2.95 to 4.00. The approved third face; the colour drains slowly, cooler and darker.')]
new={'id':'S6-4a','secs':4.0,'panels':[{'img':f'frames/S6-4a-{s}.png','name':n,'note':w+' Spec: director/PLAN-DOOR.md.'} for s,n,w in P]}
at=1+max(i for i,c in enumerate(L) if c['id'].startswith(('S6-1','S6-2','S6-3'))); L.insert(at,new); assert open(K).read()==raw,'changed, run again'
t='board/.konte.s64a.tmp'; open(t,'w').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(t,K); print([c['id'] for c in L][-6:])
