"""leaf sheet -> 6 registered doorway states in crop space."""
import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
EP=L.load(T+'openplate.png'); OPEN=[2146,123,3002,1612]; R=cbox(1228,160,1601,720); rw,rh=R[2]-R[0],R[3]-R[1]
S=L.load(up('leaf-sheet-raw')); print(S.shape)
Aref=EP[R[1]:R[3],R[0]:R[2]]; ex=[[OPEN[0]-R[0]-6,OPEN[1]-R[1]-6,OPEN[2]-R[0]+6,OPEN[3]-R[1]+6]]
chk=[]
for i in range(6):
    c,r=i%3,i//3; x=2*(c*419-(1 if c==2 else 0)); y=2*r*628
    cell=cv2.resize(S[y:y+1252,x:x+834],(rw,rh),interpolation=cv2.INTER_AREA)
    X,reg=L.register(cell,Aref,ex,scales=np.arange(0.95,1.0501,0.005)); 
    X,reg2=L.register(cell,Aref,ex,scales=np.arange(reg['scale']-0.004,reg['scale']+0.0041,0.001))
    X=L.tone(X,Aref,ex)
    zone=~L.boxmask(Aref.shape,ex); d=np.abs(L.blur(X,3)-L.blur(Aref,3)).max(2)
    print('L%d scale %.3f shift %.1f,%.1f err %.2f | frame diff mean %.1f p95 %.1f'%(i+1,reg2['scale'],reg2['dx'],reg2['dy'],reg2['err'],d[zone].mean(),np.percentile(d[zone],95)))
    F=EP.copy(); F[OPEN[1]:OPEN[3],OPEN[0]:OPEN[2]]=X[OPEN[1]-R[1]:OPEN[3]-R[1],OPEN[0]-R[0]:OPEN[2]-R[0]]; L.save(F,T+'leaf-L%d.png'%(i+1))
    chk.append(F[R[1]:R[3],R[0]:R[2]][::3,::3])
B=L.load(T+'base-full.png'); chk.append(B[R[1]:R[3],R[0]:R[2]][::3,::3])
L.save(np.hstack(chk),T+'chk-leaf.png')
