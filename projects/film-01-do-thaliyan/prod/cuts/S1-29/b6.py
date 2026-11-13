import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
P=L.load(T+'cplate.png'); X=L.load(T+'base-reg.png')
d=np.abs(L.blur(X,1.5)-L.blur(P,1.5)).max(2)
r=d[:, 2300:2800].mean(1); print('top rows', [(y,int(r[y])) for y in range(96,160,4)]); print('bottom rows', [(y,int(r[y])) for y in range(1560,1660,6)])
c=d[300:1300].mean(0); print('left cols', [(x,int(c[x])) for x in range(2100,2170,5)]); print('right cols', [(x,int(c[x])) for x in range(2950,3040,6)])
x0,y0,x1,y1=2080,80,3060,200
L.save(np.vstack([P[y0:y1,x0:x1],X[y0:y1,x0:x1]]),T+'chk-top.png')
x0,y0,x1,y1=2080,1540,3060,1680
L.save(np.vstack([P[y0:y1,x0:x1],X[y0:y1,x0:x1]]),T+'chk-bot.png')
