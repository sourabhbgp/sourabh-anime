"""S1-18a (LOW-N, 2.0 s): KEY. Plate LOW-N 2x. Amma = one whole cel per drawing (difference matte from the plate):
P18a (back), turn-1, turn-2, turn-3, P18a-turn (profile). A body quarter turn, so whole-figure drawings (not a face patch)."""
import sys; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np
from PIL import Image
D='prod/cuts/S1-18a/'; A=comp.assets('S1-18a')
N=lib.load('prod/cuts/g2/plates/gen-LOW-N.png'); H,W=N.shape[:2]
lib.save(lib.load('prod/cuts/g2/plates/LOW-N-2x.png'),A+'/plate.jpg',95)
ST=[(350,250,950,700),(820,50,960,200),(150,200,330,700),(0,850,400,941)]
# the doorway opening is taken whole from each drawing (dark hair on the dark room cannot be cut by difference);
# outside it only the plate and hand over the left jamb and the feet on the sill are cut by difference from the plate
OPEN=lib.poly([(1118,66),(1290,0),(1540,0),(1540,884),(1118,847)],N.shape,1.6)
region=lib.box((1536,300,1600,580),N.shape)   # plate over the right jamb only. Fix round 2 (R2): no difference matte on the floor below the sill (it carried a lighter patch); the floor is the plate's
names=['P18aR','turnR-1','turnR-2','turnR-3','P18aR-turn']   # fix round 1: plate on her right hand, picture RIGHT (as S1-17 ends)
imgs={}; chk=[]; imgs={}; chk=[]
for n in names:
    X=lib.load(D+n+'.png',(W,H)); X,_=lib.register(X,N,ST,n); X=lib.calib(X,N,ST)
    m=np.maximum(OPEN,lib.celmatte(X,N,region,t_soft=26,t_sharp=44,minsize=300,close=4,grow=2))
    lib.save(lib.mix(N,X,m),D+'tmp-%s.png'%n); lib.esrgan(D+'tmp-%s.png'%n,D+'tmp-%s-2x.png'%n)
    U=lib.load(D+'tmp-%s-2x.png'%n); m2=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((2*W,2*H),Image.BICUBIC),np.float32)/255
    b=lib.bbox(m2); lib.rgba(U,m2,b,A+'/%s.png'%n); imgs[n]=[n+'.png',b[0],b[1],b[2]-b[0],b[3]-b[1]]
    chk.append((n,lib.mix(np.full_like(N,[255,0,255]),lib.mix(N,X,m),m)))
lib.sheet(chk,(1000,20,1672,941),0.55,5,D+'chk-mattes.jpg')
C={'dur':2.0,'iw':3344,'ih':1882,'plate':'plate.jpg','cam':[[0,1.0*1.012,0.5,0.5],[2.0,1.05*1.012,0.52,0.5,'lin']],
   'seqs':[{'id':'amma','imgs':imgs,'breath':True,'frames':[[0,'P18aR'],[19,'turnR-1'],[24,'turnR-2'],[29,'turnR-3'],[34,'P18aR-turn']]}],
   'breath':{'from':0.0,'period':4.2,'amp':1.5},
   'glow':[1790,240,430,0.085],'moths':[[1740,340,80,60,0.7,26],[1850,300,60,70,2.9,20]],'dust':[900,300,2400,1500,6]}
comp.build('S1-18a',C)
if '--render' in sys.argv: comp.render('S1-18a')
