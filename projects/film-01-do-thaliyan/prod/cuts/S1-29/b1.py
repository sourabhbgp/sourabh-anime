import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
P=cplate(); L.save(P,T+'cplate.png')
X0=L.load(up('base-raw'),(CW,CH))
DOOR=cbox(1240,160,1590,700)      # generous: frame, opening, sill
X,reg=L.register(X0,P,[DOOR]); print(reg)
X=L.tone(X,P,[DOOR]); L.save(X,T+'base-reg.png')
d=np.abs(L.blur(X,3)-L.blur(P,3)).max(2); print('diff outside door: mean %.2f p99 %.1f'%(d[~L.boxmask(P.shape,[DOOR])].mean(), np.percentile(d[~L.boxmask(P.shape,[DOOR])],99)))
# side by side around the door at half size for the edge check
x0,y0,x1,y1=cbox(1230,150,1600,710)
L.save(np.hstack([P[y0:y1,x0:x1],X[y0:y1,x0:x1]])[::2,::2],T+'chk-door.png')
