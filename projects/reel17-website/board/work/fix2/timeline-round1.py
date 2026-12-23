"""frames.json (final) from the locked mouth chart. Run mouthtrack.py first."""
import json,sys,math; sys.path.insert(0,'projects/reel17-website/board/work/him'); from fmt import FORMAT
B='projects/reel17-website/board/work/'; H=B+'him/'; P=json.load(open(B+'mo/pos-all.json')); mouth=json.load(open(H+'mouth.json'))
# (first frame, body, mood)
T=[(0,'back',0),(102,'back-press',0),(110,'back',0),
 (118,'turn-2',0),(122,'turn-3',0),(125,'turn-3b',0),(127,'turn-4',0),(129,'turn-5',0),(132,'turn-6',0),(135,'turn-7',0),(139,'front','A'),
 (199,'front','B'),(277,'arm-a1','B'),(279,'arm-a2','B'),(281,'arm-palm','B'),
 (309,'arm-a2','C'),(311,'arm-a1','C'),(313,'arm-c1','C'),(315,'arm-c2','C'),(322,'arm-c1','C'),(324,'arm-a1','C'),(326,'front','C'),
 (372,'arm-a1','C'),(374,'arm-b1','C'),(376,'arm-b2','C'),(379,'arm-thumb','C'),
 (486,'arm-b2','C'),(488,'arm-b1','C'),(490,'arm-a1','C'),(492,'front','C'),(494,'lean-1',0),(497,'lean-2',0),(500,'lean-3',0),(503,'lean','D'),
 (584,'lean-3',0),(587,'lean-2',0),(590,'lean-1',0),(593,'turn-7',0),(596,'bye','E'),
 (654,'turn-6',0),(656,'turn-5',0),(658,'turn-4',0),(660,'turn-3b',0),(662,'turn-3',0),(665,'turn-2',0),(669,'back',0),(675,'back-press',0),(683,'back',0)]
# blinks: closed frame start; half 2, shut 3, half 2 (mood change happens on the shut frames)
BL=[141,199,238,309,346,372,456,528,578,612,640]
PAGE=(383,455)                                  # eyes on the page, reached and left inside a blink
eyes={}
for b in BL:
    for d,s in ((-2,'half'),(-1,'half'),(0,'shut'),(1,'shut'),(2,'shut'),(3,'half'),(4,'half')): eyes[b+d]=s
for d in range(314,325): eyes.setdefault(d,'page')      # glance to the keys side for the unseen tap
for d in range(378,456): eyes[d]='page' if d not in eyes or eyes[d]=='half' else eyes[d]
eyes[454]=eyes[455]='page'
settle={139:7,140:6,141:4,142:2,143:1, 596:3,597:2,598:1, 669:4,670:2,671:1}
fr=[]
for f in range(684):
    a,b,m=[t for t in T if t[0]<=f][-1]; dx=settle.get(f,0); L=[dict(file=f'layers/{b}.png',x=dx,y=0,scale=1,opacity=1)]
    def add(n):
        x,y=P[n]; L.append(dict(file=f'layers/{n}.png',x=x+dx,y=y,scale=1,opacity=1))
    e=eyes.get(f); q=None
    if m:
        if m in 'ABC': add('face-'+m)
        if e: add(('B' if (m=='C' and e=='half') else m)+'-'+e if not (m!='C' and e=='page') else 'C-page')
        q=mouth[f]; add(f'{m}-m{q}')
    elif mouth[f]: raise SystemExit(f'mouth open with no face at {f}')
    push=1.0 if f<139 else 1+.05*(f-139)/(387-139) if f<387 else 1.05+.01*(f-387)/(486-387) if f<486 else 1.06+.04*(1-math.cos(math.pi*min(1,(f-486)/21)))/2
    sl=(push-1)*486 if f<486 else (.06*486)*max(0,1-(f-486)/17)
    br=1+.0028*(.5-.5*math.cos(2*math.pi*(f-139)/104))*min(1,max(0,(f-139)/20),max(0,(654-f)/20)) if f>139 else 1
    fr.append(dict(f=f,pose=b+(f' {m}' if m else ''),mouth=q,eyes=e or 'open',him=dict(x=round(sl,2),y=0,scale=round(br,5),pivot=[757,1920]),room_push=round(push,4),layers=L))
json.dump(dict(format=FORMAT+["mouth and eyes are labels only: 0 closed, 1 slight, 2 a, 3 aa, 4 o, 5 ee; everything to draw is in layers.","him.x is already the slide for my room_push. If your camera does the slide itself, ignore him.x (chair settling sits in the layer x). him.scale is his breathing, pivot at the seat."],status='final',canvas=[1080,1920],fps=30,frame_count=684,frames=fr),open(H+'frames.json','w'),indent=0)
print('ok', sum(len(x['layers']) for x in fr))
