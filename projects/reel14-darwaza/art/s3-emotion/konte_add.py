import json
p="projects/reel14-darwaza/board/konte.json"
k=json.load(open(p)); cuts=k['cuts'] if isinstance(k,dict) else k
add={"S3-02":[("after","S3-02a.png",{"img":"frames/S3-02f.png","note":"02f NEW (front, plate B porch camera): Mummy 48 in the doorway, arms wide open on 'gale toh' / his 'Mummy, flight chhoot jayegi!'; his shoulder soft at the near left edge turning away; hopeful closed smile stalling, inner brows softly up, eyes on him with extra shine, lids still dry"})],
     "S3-03":[("after","S3-03a.png",{"img":"frames/S3-03c.png","note":"03c NEW (after the slam, before the tease): features-only edit of 03b, same body and arms half down: brows up and together, lips pressed, chin pushed up, lower lids filling and glistening, eyes on the cab off-frame; 8-frame features dissolve into 03b"})],
     "S3-05":[("after","S3-05b.png",{"img":"frames/S3-05c.png","note":"05c NEW (scene 3 peak): features-only edit of 05b: smile gone into pressed lips, inner brows up hard, eyes brimming to the edge, no falling tear"}),
              ("after","S3-05c.png",{"img":"frames/S3-05c-catch.png","note":"05c-catch: 05c with only the lips parted a little (one breath catch, open-close once, then still)"})]}
ids={p2['img'] for c in cuts for p2 in c.get('panels',[])}
for c in cuts:
  for how,anchor,panel in add.get(c.get('id'),[]):
    if panel['img'] in ids: print('exists',panel['img']); continue
    ps=c['panels']; i=[j for j,x in enumerate(ps) if x['img'].endswith(anchor)]
    ps.insert(i[0]+1 if i else len(ps),panel); ids.add(panel['img']); print('added',panel['img'],'to',c['id'])
open(p+'.tmp','w').write(json.dumps(k,indent=1,ensure_ascii=False))
import os; os.replace(p+'.tmp',p)
