import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
EP=L.load(T+'openplate.png'); X=L.load(T+'base-reg.png'); rb=L.load(T+'base-rb.png')[...,0]/255; md=L.load(T+'base-m.png')[...,0]/255
FIGBOX=cbox(1290,180,1545,705)
r=(rb>0.5)&L.boxmask(EP.shape,[FIGBOX]); r=L._keep(r,600,0)
m=np.maximum(md,np.clip(ndi.gaussian_filter(r.astype(np.float32),0.8),0,1))
c=ndi.binary_fill_holes(m>0.5); m=np.maximum(m,c.astype(np.float32)*(m>0.5))
rep=L.matte_report(m,FIGBOX,X,EP); print(rep)
full=L.paste(EP,X,m); L.save(full,T+'base-full.png'); L.save(np.repeat(m[...,None]*255,3,2),T+'base-m2.png')
a,b,c_,d=cbox(1330,185,1500,330)
g=np.repeat(m[...,None],3,2)*255
L.save(np.hstack([X[b:d,a:c_],full[b:d,a:c_],g[b:d,a:c_]]),T+'chk-head.png')
a,b,c_,d=cbox(1320,600,1520,700)
L.save(np.hstack([X[b:d,a:c_],full[b:d,a:c_]]),T+'chk-feet.png')
