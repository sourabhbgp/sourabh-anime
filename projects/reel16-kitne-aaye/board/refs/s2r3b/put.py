import json,os,shutil
from PIL import Image
os.chdir('/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board')
R='refs/s2r3b/'; G=(214,214,214)
def side(a,b,out):
    A,B=Image.open(R+a).convert('RGB'),Image.open(R+b).convert('RGB'); c=Image.new('RGB',(A.width+B.width+16,max(A.height,B.height)),G)
    c.paste(A,(0,0)); c.paste(B,(A.width+16,0)); c.save(R+out)
def stack(a,b,out):
    A,B=Image.open(R+a).convert('RGB'),Image.open(R+b).convert('RGB'); c=Image.new('RGB',(max(A.width,B.width),A.height+B.height+16),G)
    c.paste(A,(0,0)); c.paste(B,(0,A.height+16)); c.save(R+out)
for s,d in [('M1-try2.png','S2-morning-M1.png'),('M2-try2.png','S2-morning-M2.png'),('lead-a-try2.png','S2-lead-table-r3b-a.png'),('lead-b-try1.png','S2-lead-table-r3b-b.png'),
            ('hall-rain-try3.png','S2-hall-rain.png'),('papa-rain-try2.png','S2-papa-rain.png'),('knit-try1.png','S2-knitting-r3b.png')]: shutil.copy(R+s,R+d)
side('S2-morning-M1.png','S2-morning-M2.png','S2-morning.png')
stack('S2-lead-table-r3b-a.png','S2-lead-table-r3b-b.png','S2-lead-table-r3b.png')
new=[("S2-morning","The hall by morning, two views","place","9:16","NEW. Bright cool white daylight, lamp off, the window grille's shadow bars. Left: high over the TV end, the closed book on the table, a short knitting on the sofa arm. Right: low beside the sofa arm, the knitting half a sweater and the folded shawl."),
("S2-hall-rain","The hall from his right side, rainy evening","place","9:16","EDIT, new side of the approved hall, empty: 45 degrees round to his right, 1.4 m high. Blue rainy evening, lamp pool on the table, the window big, the arch with the almirah, the bat flat on top and his door behind at the left."),
("S2-papa-rain","Papa, just in from the rain","character","16:9","EDIT, state only, of Papa of evening 2: hair damp, shirt shoulders wet, a closed black umbrella hanging from his left hand, bag on the right shoulder. Heads: talking, pleased smile, neutral."),
("S2-knitting-r3b","Mummy's knitting on the sofa arm, three lengths","character","16:9","EDIT of the approved knitting (adds states): the maroon piece lying on the sofa arm, two hands, three hands, half a sweater, and the shawl folded in four."),
("S2-lead-table-r3b","The son: his right side, the shawl close, the push","character","16:9","EDIT of the approved son at the table (adds poses): from his right front over the book, the same with the tired thumb up; close in the shawl, thumb up; his hand on the full plate's far rim, then the plate a hand nearer.")]
retire={'frames/S2-mummy-chai.png','frames/S2-hall-left.png','frames/S2-knitting.png'}
for i,n,kd,a,t in new:
    json.dump({'by':'s2r3b-refs-artist','note':t,'source':'Codex image_gen'},open(f'frames/{i}.json','w'))
    shutil.copy(R+f'{i}.png',f'frames/.{i}.tmp.png'); os.replace(f'frames/.{i}.tmp.png',f'frames/{i}.png')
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
