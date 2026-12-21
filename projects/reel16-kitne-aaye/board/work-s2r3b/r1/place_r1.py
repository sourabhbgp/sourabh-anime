"""Place the r1 stills: rain baked into the E2 review copies (trimmed glass mask), 2x, frames/<id>-r1.png + json, konte slots
switched, old cuts S2-E2, S2-E3, S2-H taken out of konte (files kept). Never overwrites a frame."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
R1=os.getcwd(); os.chdir('..'); sys.path.insert(0,'.')
import cv2, rain
from lib import load, save
BOARD='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board'
rain.gm=cv2.imread(f'{R1}/layers/E2-glass-mask.png',0)/255.
ESR=os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD=os.path.expanduser('~/tools/realesrgan/models')
EY="Papa now looks at the boy (B8). "
FIX={'S2-E2b-base':EY,'S2-E2b-papa-talk':EY,'S2-E2b-armA':EY,'S2-E2b-armB':EY,
 'S2-E2b-armC':EY+'Arm redrawn, shirt and collar whole (B7). ','S2-E2b-thumb':EY+'Thumb clear of his neck, against the wall (A5). ',
 'S2-E2b-thumb-smile':EY+'Same clear thumb (A5). ','S2-E2b-blink':EY+'Thumb-smile with only the boy\'s eyes changed (A5, B7). ',
 'S2-E3b-base':'Papa a whole barefoot figure, almirah and floor clean, plate 30 % (A4, A6). ','S2-E3b-papa-chin':'Papa whole and barefoot, same body, only the head changes (A6). ',
 'S2-E3b-papa-smile':'Papa whole and barefoot, same body, only the head changes (A6). ','S2-E3b-papa-turn':'Barefoot, no almirah pieces in his layer (A6). ',
 'S2-E3b-empty':'Clean room, no ghost of Papa, plate 30 % (A4, A6). ','S2-E3b-down1':'Whole hand, thumb and four fingers (B7). ','S2-E3b-down2':'On the clean room (A6). ',
 'S2-E3b-down3':'Open hand, palm down, tips at the plate\'s far rim (A4). ',
 'S2-P-contact':'Room lit as in E3, no rug, plate 34 %, bare forearm (A1, A4). ','S2-P-slide-mid':'Lit room; hand on the rim, whole plate, whole shawl (A1, A2, A3). ',
 'S2-P-slide-end':'Lit room; hand on the rim, whole shawl; only the eyes change on the face (A1, A2, A3). ','S2-P-breath':'Built from the clean slide-end, shawl only (A3). '}
SRC=lambda f:f[3:]
for f in FIX: assert not os.path.exists(f'{BOARD}/frames/{f}-r1.png'), f
os.makedirs(f'{R1}/out2x',exist_ok=True); os.makedirs(f'{R1}/review1x',exist_ok=True)
def one(a):
    k,f=a; s=f'{R1}/out/{SRC(f)}.png'
    if 'E2b' in f: r=f'{R1}/review1x/{SRC(f)}.png'; save(rain.bake(load(s),phase=.13*k),r); s=r
    x=f'{R1}/out2x/{f}-r1.png'; subprocess.run([ESR,'-i',s,'-o',x,'-m',MOD,'-n','realesr-animevideov3','-s','2'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return f,x
with ThreadPoolExecutor(2) as ex: res=list(ex.map(one,enumerate(FIX)))
p=f'{BOARD}/konte.json'; raw=open(p,encoding='utf-8').read(); kj=json.loads(raw); n=0
for f,x in res:
    img=cv2.imread(x); assert img is not None and img.shape[1]==1882, (f,None if img is None else img.shape)
    json.dump({'by':'s2r3b-art','note':'Fix round 1: '+FIX[f]+'Report: board/FIXES-S2R3B-R1-REPORT.md','source':f'work-s2r3b/r1/out2x/{f}-r1.png'},open(f'{BOARD}/frames/{f}-r1.json','w'))
    cv2.imwrite(f'{BOARD}/frames/.{f}-r1.tmp.png',img); os.replace(f'{BOARD}/frames/.{f}-r1.tmp.png',f'{BOARD}/frames/{f}-r1.png')
OLD={'S2-E2','S2-E3','S2-H'}; kj['cuts']=[c for c in kj['cuts'] if c['id'] not in OLD]
for c in kj['cuts']:
    for q in c.get('panels',[]):
        f=os.path.basename(q.get('img',''))[:-4]
        if f in FIX:
            q['img']=f'frames/{f}-r1.png'; n+=1
            t=q['note'].replace('Plate moved by code (same pixels, layer layers/P-plate.png over layers/P-table.png), hand drawn at the new rim. ','')
            q['note']='Fix round 1: '+FIX[f]+t.replace('work-s2r3b/ (1x stills in out/, layers in layers/)','work-s2r3b/r1/ (1x stills in out/, layers in layers/)').replace('layers/E3-','r1/layers/E3-').replace('layers/E2-glass-mask','r1/layers/E2-glass-mask')
assert n==20,n
open(f'{BOARD}/.konte.tmp','w',encoding='utf-8').write(json.dumps(kj,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else '')); os.replace(f'{BOARD}/.konte.tmp',p)
print('switched',n,[c['id'] for c in kj['cuts'] if c['id'].startswith('S2')])
