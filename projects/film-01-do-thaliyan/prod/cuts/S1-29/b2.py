import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
B=L.load(T+'base-reg.png'); X0=L.load(up('stop-raw'),(CW,CH))
FIG=cbox(1290,185,1540,700)
X,reg=L.register(X0,B,[FIG]); print(reg); X=L.tone(X,B,[FIG]); L.save(X,T+'stop-reg.png')
out=~L.boxmask(B.shape,[FIG]); d=np.abs(L.blur(X,3)-L.blur(B,3)).max(2); print('diff outside fig: mean %.2f p99 %.1f'%(d[out].mean(),np.percentile(d[out],99)))
x0,y0,x1,y1=cbox(1260,170,1570,710)
a,b=B[y0:y1,x0:x1],X[y0:y1,x0:x1]
L.save(np.hstack([a,b,0.5*a+0.5*b])[::2,::2],T+'chk-stop.png')
