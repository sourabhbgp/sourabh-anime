"""S1-29 (DOOR-M whole, 84 f): layers + spec. Run: prod/lib/py prod/cuts/S1-29/build.py [--render]
plate = DOOR-M 2x (door closed, empty). door = ONE fixed rectangle (the opening), rigid: leaf states L1..L6 then 'open'
(the empty dim room). amma = the ONE base drawing (figure matte), head-tip states t1, t2 = the base with only the head
changed. The step to the threshold edge = the base layer scaled and slid as a whole (print identical)."""
import sys, json; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
from PIL import Image
OPEN=[2146,123,3002,1612]; FIGBOX=cbox(1290,180,1545,705)
EP=L.load(T+'openplate2.png'); X=L.load(T+'base-fit.png'); m=L.load(T+'base-fit-m.png')[...,0]/255
have=lambda n: os.path.exists(T+n)
# ---- door layer (rigid rectangle, plate px)
door={}; rgb,_,dbox=to_plate(EP,None,OPEN); L.save(rgb,A+'door-open.png'); door['open']='door-open.png'
for i in range(1,7):
    if have('leaf-L%d.png'%i):
        rgb,_,_=to_plate(L.load(T+'leaf-L%d.png'%i),None,OPEN); L.save(rgb,A+'door-L%d.png'%i); door['L%d'%i]='door-L%d.png'%i
# ---- amma layer: one box for every state
poses={'base':(X,m)}
for n in ('t1','t2'):
    if have('amma-%s.png'%n): poses[n]=(L.load(T+'amma-%s.png'%n), L.load(T+'amma-%s-m.png'%n)[...,0]/255)
U=np.max([p[1] for p in poses.values()],0); bb=L.bbox(U,pad=18,mult=6)
for n,(Xp,mp) in poses.items():
    rgb,a,abox=to_plate(Xp,mp,bb); Image.fromarray(np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).astype(np.uint8),'RGBA').save(A+'amma-%s.png'%n)
    full=np.zeros((1882,3344),np.float32); full[abox[1]:abox[1]+abox[3],abox[0]:abox[0]+abox[2]]=a
    print(n, abox, 'area', int((a>0.5).sum()))
ys,xs=np.where(poses['base'][1]>0.5); feet=[float(2*CROP[0]+xs.mean()*2/K), float(2*CROP[1]+ys.max()*2/K)]; print('feet origin (plate px)',feet,'height (master px)',(ys.max()-ys.min())/K)
ls=[[0,None],[15,'L1'],[17,'L2'],[19,'L3'],[22,'L4'],[25,'L5'],[28,'L6'],[31,'open']]
dsched=[s for s in ls if s[1] is None or s[1] in door]
if len(dsched)==2: dsched=[[0,None],[15,'open']]
TWO='--two' in sys.argv      # card timing: two head-tip drawings (f74, f80). Default: one (t2 at f74), because the f80 swap is under the gate's 400 px floor
asched=[[0,None],[31,'base']]+([[74,'t1'],[80,'t2']] if TWO else [[74,'t2']])
S={'cut':'S1-29','frames':84,'iw':3344,'ih':1882,
   'cam':[{'f':0,'z':1.0,'cx':0.5,'cy':0.5},{'f':84,'z':1.0+0.06*84/72,'cx':0.5+0.022*84/72,'cy':0.5,'ease':'lin'}],
   'layers':[{'id':'plate','src':'plate.png'},
             {'id':'dapple','src':'dapple.png','blend':'multiply','box':[700,230],'slide':[[0,0,0],[84,16,7]]},
             {'id':'door','rigid':True,'box':dbox,'states':door,'sched':dsched},
             {'id':'amma','figure':True,'box':abox,'states':{n:'amma-%s.png'%n for n in poses},'sched':asched,'origin':feet,
              'scale':[[55,1.0],[56,1.011],[59,1.011],[60,1.021],[63,1.021],[64,1.031],[67,1.031],[68,1.03]],
              'slide':[[55,0,0],[56,-2,12],[59,-2,12],[60,1,24],[63,1,24],[64,0,37],[67,0,37],[68,0,36]],
              'breath':{'from':31/24,'period':4.2,'amp':1.2}}],
   'kit':{'dust':[900,300,2500,1300,7,0.5]}}
if not TWO: S['layers'][-1]['states'].pop('t1',None)
json.dump(S,open(D+'spec.json','w'),indent=1)
if '--render' in sys.argv:
    import s1comp; s1comp.render(s1comp.build(D+'spec.json','video/s1-prod/s1-29'+('-two' if TWO else ''),A),'render/cuts/S1-29'+('-twostep' if TWO else '')+'.mp4')
