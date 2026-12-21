# the stills of scene 4 in film order -> work-s4/out/final/<slot>.png (1x), their difference layers, and the checks
from lib4 import *
os.makedirs(D+'out/final',exist_ok=True); os.makedirs(D+'layers/diff',exist_ok=True)
o=lambda n:load(D+'out/'+n+'.png')
def over(a,b,base):  # a with every change b has against base
    m=(np.abs(b-base).max(2)>1).astype(np.uint8); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(3,3),.7); return paste(a,b,m)
A=o('S4-1-ask'); X={}
X['S4-1a']=(A,'Standing, before he asks'); X['S4-1b']=(o('S4-1-away'),'Eyes go away first'); X['S4-1c']=(o('S4-1-aa'),'"Mummy..."')
X['S4-1d']=(o('S4-1-knit2'),'She knits on (second needle state)'); X['S4-1e']=(over(o('S4-1-park'),o('S4-1-o'),A),'Needles parked, her hand on the ball, he talks'); X['S4-1f']=(over(o('S4-1-ballmid'),o('S4-1-ee'),A),'The ball comes off the seat, he talks')
X['S4-1g']=(o('S4-1-balldown'),'Ball in her lap: the seat is free'); X['S4-1h']=(over(o('S4-1-balldown'),o('S4-1-eased'),A),'Brows ease'); X['S4-1i']=(o('S4-1-sit'),'He starts to sit')
K=o('S4-2-key'); B3=o('S4-3-key'); bl=o('S4-3-blink'); s=70/161; M=np.float32([[s,0,360-s*383],[0,s,814-s*455]])
W=cv2.warpAffine(cv2.GaussianBlur(bl,(0,0),1.0),M,(K.shape[1],K.shape[0]),flags=cv2.INTER_AREA); m=np.zeros(K.shape[:2],np.float32)
for c,ax in (((351,815),(37,19)),((425,835),(26,21))): cv2.ellipse(m,c,ax,18,0,360,1,-1)
m=cv2.GaussianBlur(m,(0,0),2); Bk=paste(K,W,m)
for k,(n,t) in {'a':('seated','Beside her, she smiles at him'),'b':('tip1','He begins to tip'),'c':('tip2','Halfway down, eyes on the wool again'),'d':('held','Cheek on her sleeve, shoulders still up'),'e':('sink1','Shoulders begin to let go'),'f':('key','The whole weight lands')}.items(): X['S4-2'+k]=(o('S4-2-'+n),t)
X['S4-2g']=(Bk,'One blink'); X['S4-2h']=(o('S4-2-knit2'),'She knits on (second needle state)')
for k,(n,t) in {'a':('key','The lean, close'),'b':('blink','Blink'),'c':('breath','Breath in, about to speak'),'d':('stop','"Kitne aaye?": his eyes stop'),'e':('press','Lips close'),'f':('pressdown','Eyes drop'),'g':('off1','The head comes off her sleeve'),'h':('off','A gap between them'),'i':('off-aa','"Abhi nahi aaya." (open)'),'j':('off-ee','"Abhi nahi aaya." (wide)'),'k':('off-bh','"Abhi nahi aaya." (lips shut)'),'l':('knit2','Her hand works on (second state)')}.items(): X['S4-3'+k]=(o('S4-3-'+n),t)
for k,(n,t) in {'a':('straight','He straightens, eyes down'),'b':('cover','The thin cover smile'),'c':('aa-wool','"Aa jayega." (open)'),'d':('o-wool','"Aa jayega." (round)'),'e':('ee-look','"Aap tension mat lo." She looks at him'),'f':('cover-look','She smiles, he holds the cover'),'g':('slip1','Her eyes back on the wool, the smile goes'),'h':('slip2','The face she does not see'),'i':('rise','He gets up'),'j':('knit2','She knits on (second needle state)')}.items(): X['S4-4'+k]=(o('S4-4-'+n),t)
for k,(n,t) in {'a':('up','Turned to go'),'b':('out','Out of the picture'),'c':('alone','She knits beside the empty seat'),'d':('knit2','Second needle state'),'e':('look','Her hands stop, she looks at the empty seat')}.items(): X['S4-5'+k]=(o('S4-5-'+n),t)
if __name__=='__main__':
    import json
    base={'S4-1':'S4-1a','S4-2':'S4-2f','S4-3':'S4-3a','S4-4':'S4-4f','S4-5':'S4-5c'}; rep={}
    for k,(a,t) in X.items():
        save(a,D+'out/final/'+k+'.png'); b=X[base[k[:4]]][0]; d=np.abs(np.round(a)-np.round(b)).max(2)>0; m=cv2.morphologyEx((np.abs(a-b).max(2)>18).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        ys,xs=np.where(m>0); rep[k]=[t,round(float(d.mean()*100),1),[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())] if len(xs) else []]
        if k!=base[k[:4]]: cv2.imwrite(D+'layers/diff/'+k+'.png',np.dstack([np.clip(a,0,255)[...,::-1],d*255]).astype(np.uint8))
        hs=cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); w=((hs[...,0]>168)|(hs[...,0]<3))&(hs[...,1]>170)&(hs[...,2]>90); rep[k].append(a[w].mean(0).round().astype(int).tolist())
    json.dump(rep,open(D+'out/info/report.json','w'),indent=0); print(len(X)); [print(k,v[1],v[2],v[3]) for k,v in rep.items()]
