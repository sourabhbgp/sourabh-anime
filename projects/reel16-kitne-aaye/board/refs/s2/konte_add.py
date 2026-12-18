import json,os
p='konte.json'; raw=open(p,encoding='utf-8').read(); k=json.loads(raw)
new=[("S2-cup","Papa's cup with the chip, and the school book","character","16:9","EDIT of the cream cup of scene 1: one small dark chip under the rim. Comes back in the last scene. With it the closed school book. No props kind in Studio."),
("S2-mummy-chai","Mummy, another evening","character","16:9","EDIT: plum saree with a cream border, same mustard blouse. Bent over the cup, caught with one eye open, laughing at herself."),
("S2-hall-left","Hall, looking left, the bat on the almirah","place","9:16","EDIT of the hall of scene 1: lower camera along the table. Bat on the almirah, his door half open, rose and violet sky."),
("S2-hall-right","Hall, looking right, the TV side","place","9:16","NEW view of the same hall: camera at table height, TV off, hanging plant. Mummy will kneel here."),
("S2-papa-kurta","Papa, another evening","character","16:9","EDIT, clothes only: blue-grey kurta, sleeves rolled, no sweater. LEFT hand out, waiting for his chai.")]
c=[c for c in k['cuts'] if c['id']=='S0-REF'][0]; have={x['img'] for x in c['panels']}
for i,n,kd,a,t in new:
    if f'frames/{i}.png' not in have: c['panels'].append(dict(img=f'frames/{i}.png',name=n,kind=kd,aspect=a,scenes=['S2'],note=t))
out=json.dumps(k,ensure_ascii=False,indent=1)
assert json.dumps(json.loads(raw),ensure_ascii=False,indent=1).strip()==raw.strip(),'format differs'
open('.konte.tmp','w',encoding='utf-8').write(out+('\n' if raw.endswith('\n') else '')); os.replace('.konte.tmp',p)
