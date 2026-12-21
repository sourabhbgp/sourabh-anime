import json,os,shutil
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
new=[("S2-view","The hall from the table: the one view of scene 2","place","9:16","EDIT of the approved hall, empty: lower and nearer camera behind the table's right end, looking along the table to the arch. Bat flat on the almirah, his door half open, rose and violet dusk, lamp on out of frame. Drawn wide for a push to 1.30."),
("S2-plate","His plate three ways, and the open book","character","16:9","NEW props sheet (no props kind in Studio). Steel thali, bowl and spoon: clean, half eaten, full and untouched (the plate of scene 8). Top row from 25 degrees above, bottom row from straight above. The green school book open, print as grey lines only."),
("S2-papa-days","Papa, three evenings home from work","character","16:9","EDIT, clothes only, of Papa of scene 1: sky blue shirt; white striped shirt, sleeves rolled; the same with a dark slate sleeveless sweater. Brown office bag on his right shoulder, watch on the left wrist. Heads: the question without words, and pleased."),
("S2-lead-table","The son at the table, and the shawl","character","16:9","EDIT, pose and shawl only, of the approved lead: sitting cross-legged at the table over his book; the same in Mummy's dusty rose-brown shawl, open in front; turned to Papa with a thumb up; his right hand thumb up, large."),
("S2-knitting","Mummy's knitting, two evenings","character","16:9","NEW: only her hands and lap. Plum saree, a maroon ribbed band one hand long; teal saree, the same piece three hands long. The maroon of the sister's sweater.")]
retire={'frames/S2-cup.png','frames/S2-hall-right.png','frames/S2-papa-kurta.png'}
for i,*_ ,note in [(n[0],n[4]) for n in new]: pass
for i,n,kd,a,t in new:
    json.dump({'by':'s2v5-refs-artist','note':t,'source':'Codex image_gen'},open(f'frames/{i}.json','w'))
    shutil.copy(f'refs/s2v5/{i}.png',f'frames/.{i}.tmp.png'); os.replace(f'frames/.{i}.tmp.png',f'frames/{i}.png')
p='konte.json'; raw=open(p,encoding='utf-8').read(); k=json.loads(raw)
assert json.dumps(json.loads(raw),ensure_ascii=False,indent=1).strip()==raw.strip(),'format differs'
c=[c for c in k['cuts'] if c['id']=='S0-REF'][0]
gone=[x['img'] for x in c['panels'] if x['img'] in retire]; c['panels']=[x for x in c['panels'] if x['img'] not in retire]
have={x['img'] for x in c['panels']}
for i,n,kd,a,t in new:
    if f'frames/{i}.png' not in have: c['panels'].append(dict(img=f'frames/{i}.png',name=n,kind=kd,aspect=a,scenes=['S2'],note=t))
out=json.dumps(k,ensure_ascii=False,indent=1)
open('.konte.tmp','w',encoding='utf-8').write(out+('\n' if raw.endswith('\n') else '')); os.replace('.konte.tmp',p)
print('retired',gone)
