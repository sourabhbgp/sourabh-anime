import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
day=np.asarray(Image.open('day-reg.png').convert('RGB')).astype(np.float32)
H,W=day.shape[:2]
cur=[(355,300),(353,340),(348,380),(343,420),(338,460),(331,500),(323,540),(315,580),(305,620),(292,660),(276,700),(268,740),(271,780),(279,820),(285,860),(290,900),(295,935)]
win=cur+[(645,928),(648,392),(560,345),(365,295)]
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(win,fill=255); inwin=np.asarray(m)>0
inwin=nd.binary_erosion(inwin,iterations=3)   # stay off the curtain edge
lum=day@np.array([.299,.587,.114],np.float32)
R,G,B=day[...,0],day[...,1],day[...,2]
# grille/frame: dark brown (R>=B), thin straight lines
dark=(lum<95)&(R>=B-10)
h=nd.binary_opening(dark,structure=np.ones((1,25)))
v=nd.binary_opening(dark,structure=np.ones((25,1)))
bars=nd.binary_dilation(h|v,iterations=1)
glass=inwin&~bars
glass=nd.binary_opening(glass,iterations=1)
# drop tiny islands
lab,n=nd.label(glass); sz=nd.sum(glass,lab,range(1,n+1)); keep=np.isin(lab,1+np.where(sz>40)[0]); glass&=keep
# drop wall pieces: components touching the polygon edge away from the curtain
edge=inwin&~nd.binary_erosion(inwin,iterations=2)
ys=np.array([p[1] for p in cur]); xs=np.array([p[0] for p in cur])
cx=np.interp(np.arange(H),ys,xs,left=10000,right=10000)
yy,xx=np.mgrid[0:H,0:W]
curzone=xx<(cx[:,None]+12)
bad_edge=edge&~curzone
lab,n=nd.label(glass)
badl=np.unique(lab[nd.binary_dilation(bad_edge,iterations=2)&(lab>0)])
glass&=~np.isin(lab,badl)
Image.fromarray((glass*255).astype(np.uint8)).save('glass-mask.png')
vis=day.copy(); vis[glass]=vis[glass]*0.4+np.array([255,0,255])*0.6
Image.fromarray(vis.astype(np.uint8)).crop((250,280,670,960)).save('_glassmask_vis.png')
print('glass px',glass.sum())
