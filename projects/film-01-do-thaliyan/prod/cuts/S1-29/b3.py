import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
P=L.load(T+'cplate.png'); X=L.load(T+'base-reg.png'); rb=L.load(T+'base-rb.png')[...,0]/255
# opening rectangle: where the base differs from the closed plate inside the frame -> measure its sides
d=np.abs(L.blur(X,2)-L.blur(P,2)).max(2); x0,y0,x1,y1=cbox(1240,160,1590,700)
dd=d[y0:y1,x0:x1]>30; cols=dd.mean(0); rows=dd.mean(1)
cx=np.where(cols>0.5)[0]; ry=np.where(rows>0.5)[0]
print('opening in crop px: x %d..%d y %d..%d'%(x0+cx.min(),x0+cx.max(),y0+ry.min(),y0+ry.max()))
print('in master px: x %.1f..%.1f y %.1f..%.1f'%((x0+cx.min())/K+CROP[0],(x0+cx.max())/K+CROP[0],(y0+ry.min())/K+CROP[1],(y0+ry.max())/K+CROP[1]))
print('rembg area',int((rb>0.5).sum()), 'bbox',L.bbox(rb))
