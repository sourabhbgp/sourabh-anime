"""frames.json (final) from the locked mouth chart. Run mouthtrack.py first."""
import json,sys,math; sys.path.insert(0,'projects/reel17-website/board/work/him'); from fmt import FORMAT
B='projects/reel17-website/board/work/'; H=B+'him/'; P=json.load(open(B+'mo/pos-all.json')); mouth=json.load(open(H+'mouth.json'))
# (first frame, body, mood)
T=[(0,'back',0),(102,'back-press',0),(110,'back',0),
 (118,'turn-1h',0),(120,'turn-2n',0),(122,'turn-3n',0),(124,'turn-3d',0),(126,'turn-3c',0),(127,'turn-3bn',0),(128,'turn-4n',0),(130,'turn-5n',0),(132,'turn-6n',0),(135,'turn-7n',0),(139,'front','A'),
 (199,'front','B'),(238,'tilt-1','T'),(240,'tilt-2','T'),(266,'tilt-1','T'),(269,'front','B'),(277,'arm-a1','B'),(279,'arm-a2','B'),(281,'arm-palm','B'),
 (304,'arm-a2','B'),(306,'look-1',0),(309,'bye-h1',0),(311,'bye-h2',0),(313,'turn-3c',0),(315,'turn-3e',0),(317,'key-up',0),(319,'key-down',0),(322,'key-up',0),
 (326,'turn-3bs',0),(328,'turn-4s',0),(330,'look','C'),
 (373,'rise','C'),(376,'arm-b1','C'),(378,'arm-b2','C'),(381,'arm-thumb','C'),
 (486,'arm-b2','C'),(488,'arm-b1','C'),(490,'arm-a1','C'),(492,'front','C'),(494,'lean-1',0),(497,'lean-2',0),(500,'lean-3',0),(503,'lean','D'),
 (584,'lean-3',0),(587,'lean-2',0),(590,'lean-1',0),(593,'lean-m',0),(595,'turn-7',0),(597,'bye','E'),
 (650,'bye-h1',0),(653,'bye-h2',0),(656,'turn-3c',0),(658,'turn-3d',0),(660,'turn-3n',0),(662,'turn-2n',0),(665,'turn-1h',0),(667,'back',0),(675,'back-press',0),(683,'back',0)]
# blinks: closed frame start; half 2, shut 3, half 2 (mood change happens on the shut frames)
BL=[141,199,238,330,373,456,528,578,612,640]
PAGE=(383,455)                                  # eyes on the page, reached and left inside a blink
eyes={}
for b in BL:
    for d,s in ((-2,'half'),(-1,'half'),(0,'shut'),(1,'shut'),(2,'shut'),(3,'half'),(4,'half')): eyes[b+d]=s
for d in range(378,456): eyes[d]='page' if d not in eyes or eyes[d]=='half' else eyes[d]
eyes[454]=eyes[455]='page'
settle={139:7,140:6,141:4,142:2,143:1, 597:3,598:2,599:1, 667:4,668:3,669:2,670:1}
for f in range(531,535): mouth[f]=4                # round on "ho"
for f in range(567,572): mouth[f]=1                # small open shape on "bio mein", not a surprised o
def breath(f):                                     # shoulders rise and fall, 5 to 9 s, px; the drop at 196 to 206 is his heard breath out
    c=lambda a,b:.5-.5*math.cos(math.pi*min(1,max(0,(f-a)/(b-a))))
    return round(2*(c(146,166)-c(168,182))+5*(c(184,196)-c(196,206))+4*(c(210,234)-c(238,262)))
fr=[]
for f in range(684):
    a,b,m=[t for t in T if t[0]<=f][-1]; dx=settle.get(f,0); br_=breath(f) if (b=='front' and f<277) or m=='T' else 0; L=[dict(file=f'layers/{b}'+(f'-b{br_}' if br_ else '')+'.png',x=dx,y=0,scale=1,opacity=1)]
    def add(n):
        q_={'look':'in-','rise':'inr-'}.get(b,'')+n; n=q_ if q_ in P else n      # overlays that stop inside the jaw
        x,y=P[n]; L.append(dict(file=f'layers/{n}.png',x=x+dx,y=y-br_,scale=1,opacity=1))
    e=eyes.get(f); q=None
    if m:
        if m in 'ABC': add('face-'+m)
        if m=='T':
            if e: add(f'{b}-{e}')
            add(f'{b}-m{mouth[f]}')
        elif e: add(('B' if (m=='C' and e=='half') else m)+'-'+e if not (m!='C' and e=='page') else 'C-page')
        q=mouth[f]
        if m=='A':                                 # surprise first; the smile comes after the line
            k={0:0,1:5,2:2,3:3,4:1,5:4}[q]
            if q==0: k=1 if 146<=f<154 else 6 if 183<=f<187 else 7 if f>=187 else 0
            add(f'F-m{k}'); q=1 if k==1 else q
        elif m!='T': add(f'{m}-m{q}')
    elif mouth[f]: raise SystemExit(f'mouth open with no face at {f}')
    push=1.0 if f<139 else 1+.05*(f-139)/(387-139) if f<387 else 1.05+.01*(f-387)/(486-387) if f<486 else 1.06+.04*(1-math.cos(math.pi*min(1,(f-486)/21)))/2
    sl=(push-1)*486 if f<486 else (.06*486)*max(0,1-(f-486)/17)
    br=1+.0028*(.5-.5*math.cos(2*math.pi*(f-139)/104))*min(1,max(0,(f-139)/20),max(0,(654-f)/20)) if f>139 else 1
    fr.append(dict(f=f,pose=b+(f' {m}' if m else ''),mouth=q,eyes=e or 'open',him=dict(x=round(sl,2),y=0,scale=round(br,5),pivot=[757,1920]),room_push=round(push,4),layers=L))
json.dump(dict(format=FORMAT+["mouth and eyes are labels only: 0 closed, 1 slight, 2 a, 3 aa, 4 o, 5 ee; everything to draw is in layers.","him.x is already the slide for my room_push. If your camera does the slide itself, ignore him.x (chair settling sits in the layer x). him.scale is his breathing, pivot at the seat."],status='final',canvas=[1080,1920],fps=30,frame_count=684,frames=fr),open(H+'frames.json','w'),indent=0)
print('ok', sum(len(x['layers']) for x in fr))
