"""S1-29 round 1 build: layers + spec (+ --render). Run after r1a.py, r1b.py, r1c.py: prod/lib/py prod/cuts/S1-29/build_r1.py --render
Layer order (METHOD, S1-29 pilot rules): plate (door closed) < dapple < room (the empty open room, one fixed rectangle)
< contact shadow (multiply) < amma (the ONE base drawing; step = feet and hem part edits; head tip = head part edits)
< door leaf (alpha only on the leaf, states L1..L6). The figure is in no door cell."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
from PIL import Image
R1='/tmp/s1lib/s29r1/'; OPEN=[2146,123,3002,1612]
EPw=L.load(R1+'room.png'); rgb,_,dbox=to_plate(EPw,None,OPEN); L.save(rgb,A+'room-open.png')
door={}
for i in range(1,7):
    Xl=L.load(R1+'leafrgb-L%d.png'%i)      # the woman of the sheet painted out; L1, L2 keep only her fingers on the free edge
    a=L.load(R1+'leaf-a-L%d.png'%i)[...,0]/255; rgb,al,_=to_plate(Xl,a,OPEN)
    Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(al,0,1)*255]).astype(np.uint8),'RGBA').save(A+'leaf-L%d.png'%i); door['L%d'%i]='leaf-L%d.png'%i
names=['base','sA','sB','t1','t2']; P={n:(L.load(R1+'pose-%s.png'%n),L.load(R1+'pose-%s-m.png'%n)[...,0]/255) for n in names}
U=np.max([p[1] for p in P.values()],0); bb=L.bbox(U,pad=18,mult=6)
for n,(X,m) in P.items():
    rgb,a,abox=to_plate(X,m,bb)
    g=ndi.binary_fill_holes(a>0.5)&~(a>0.5); lab,k=ndi.label(g)        # pinholes (the gate: enclosed pieces under 150 px) back into the matte
    if k: a=np.maximum(a,0.75*np.isin(lab,1+np.where(ndi.sum(g,lab,range(1,k+1))<150)[0]))
    Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).astype(np.uint8),'RGBA').save(A+'amma-%s.png'%n)
# contact shadow under the feet: the matte's foot band, pushed down and blurred, as a multiply map (never in the matte)
ys,xs=np.where(P['base'][1]>0.5); fy=int(ys.max()); fx=float(xs[ys>fy-40].mean())
sb=[bb[0]-60,fy-90,bb[2]+60,fy+60]; sh={}
for n in ('base','sA','sB'):
    m=P[n][1].copy(); m[:fy-34]=0; s=ndi.gaussian_filter(np.roll(m,7,0),(5,13)); S=1-0.6*np.clip(s*1.3,0,1)
    r,_,shbox=to_plate(np.repeat(S[...,None]*255,3,2),None,sb); L.save(r,A+'cshadow-%s.png'%n); sh[n]='cshadow-%s.png'%n
feet=[float(2*CROP[0]+fx*2/K), float(2*CROP[1]+fy*2/K)]; print('amma box',abox,'feet origin (plate px)',feet,'height master px %.1f'%((ys.max()-ys.min())/K),'feet master y %.1f'%(fy/K+CROP[1]))
SC=[[59,1.0],[60,1.005],[63,1.005],[64,1.015]]; SL=[[59,0,0],[60,0,2],[63,0,2],[64,0,11],[67,0,10]]
step=[[56,'sA'],[60,'sB'],[64,'base']]
S={'cut':'S1-29','frames':84,'iw':3344,'ih':1882,
   'cam':[{'f':0,'z':1.0,'cx':0.5,'cy':0.5},{'f':84,'z':1.0+0.06*84/72,'cx':0.5+0.022*84/72,'cy':0.5,'ease':'lin'}],
   'layers':[{'id':'plate','src':'plate.png'},
             {'id':'dapple','src':'dapple.png','blend':'multiply','box':[700,230],'slide':[[0,0,0],[84,16,7]]},
             {'id':'room','rigid':True,'box':dbox,'states':{'open':'room-open.png'},'sched':[[0,None],[15,'open']]},
             {'id':'cshadow','blend':'multiply','box':shbox,'states':sh,'sched':[[0,None],[15,'base']]+step,'origin':feet,'scale':SC,'slide':SL},
             {'id':'amma','figure':True,'box':abox,'states':{n:'amma-%s.png'%n for n in names},
              'sched':[[0,None],[15,'base']]+step+[[74,'t1'],[80,'t2']],'origin':feet,'scale':SC,'slide':SL,
              'breath':{'from':31/24,'period':4.2,'amp':1.2}},
             {'id':'door','rigid':True,'box':dbox,'states':door,'sched':[[0,None],[15,'L1'],[17,'L2'],[19,'L3'],[22,'L4'],[25,'L5'],[28,'L6'],[31,None]]}],
   'free':[17,19],   # she is the same base drawing, hidden behind the leaf at L1 and L2: the gate cannot see her line art there
   'kit':{'dust':[900,300,2500,1300,7,0.5]}}
json.dump(S,open(D+'spec.json','w'),indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D+'spec.json','video/s1-prod/s1-29',A),'render/cuts/S1-29.mp4')
