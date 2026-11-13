import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
P=L.load(T+'cplate.png'); X=L.load(T+'base-reg.png'); rb=L.load(T+'base-rb.png')[...,0]/255
FIGBOX=cbox(1290,180,1545,705)
fig=(rb>0.3)&L.boxmask(P.shape,[FIGBOX]); hole=ndi.binary_dilation(fig,iterations=14)
E0=rowfill(X,hole)
# soften the fill a little vertically inside the hole only (row streaks)
E1=E0.copy(); sm=ndi.gaussian_filter(E0,(6,0,0)); E1[hole]=sm[hole]
OPEN=[2140,138,2990,1606]      # opening + a few px of the inner frame edge, crop px (rigid rectangle)
EP=P.copy(); x0,y0,x1,y1=OPEN; EP[y0:y1,x0:x1]=E1[y0:y1,x0:x1]; L.save(EP,T+'openplate.png')
full,m,info=L.pose(T+'base-reg.png',base=EP,plate=EP,exclude=[FIGBOX],inbox=FIGBOX,method='diff')
L.save(full,T+'base-full.png'); L.save(np.repeat(m[...,None]*255,3,2),T+'base-m.png')
print('diff matte vs rembg: iou %.3f'%(((m>0.5)&(rb>0.5)).sum()/((m>0.5)|(rb>0.5)).sum()))
a,b,c,d=cbox(1255,170,1570,710)
g=np.repeat(m[...,None],3,2)*255
L.save(np.hstack([EP[b:d,a:c],full[b:d,a:c],g[b:d,a:c]])[::2,::2],T+'chk-open.png')
