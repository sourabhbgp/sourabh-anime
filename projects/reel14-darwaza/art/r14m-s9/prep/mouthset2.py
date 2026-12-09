import numpy as np, cv2
from PIL import Image, ImageDraw
import scipy.ndimage as nd
S="/private/tmp/claude-501/s/226154553389/scratchpad/s9/"
base=np.asarray(Image.open(S+"plates/her-base.png").convert("RGB"),np.float32)
H,W=base.shape[:2]
reg={n:np.load(S+f"up/{n}-reg.npy") for n in ["m1","m2"]}
poly=[(150,240),(260,165),(430,165),(570,225),(615,320),(605,390),(565,450),(470,525),(330,545),(205,480),(165,390)]
pm=Image.new("L",(W,H),0); ImageDraw.Draw(pm).polygon([(x+520,y+900) for x,y in poly],fill=255)
P=np.asarray(pm)>0
d=np.maximum(np.abs(reg["m1"]-base).mean(2),np.abs(reg["m2"]-base).mean(2))
d=cv2.GaussianBlur(d,(0,0),2)
m=(d>12)&P
lab,n=nd.label(m); sizes=nd.sum(m,lab,range(1,n+1))
keep=np.isin(lab,1+np.where(sizes>300)[0])
keep=nd.binary_closing(keep,iterations=14)
keep=nd.binary_fill_holes(keep)
keep=nd.binary_dilation(keep,iterations=8)&nd.binary_dilation(P,iterations=4)
mask=cv2.GaussianBlur(keep.astype(np.float32),(0,0),4)
np.save(S+"up/mouthmask.npy",mask)
vis=base.copy(); vis[...,1]=vis[...,1]*(1-0.5*mask)+255*0.5*mask
Image.fromarray(np.clip(vis,0,255).astype(np.uint8)).crop((520,900,1300,1560)).save(S+"maskvis.png")
# seam check: residual between composite and base just outside the mask core
for nm in ["m1","m2"]:
    c=base*(1-mask[...,None])+reg[nm]*mask[...,None]
    np.save(S+f"up/{nm}-comp.npy",c)
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).crop((520,900,1300,1560)).save(S+f"comp-{nm}.png")
row=Image.new("RGB",(3*780,660))
for i,nm in enumerate(["comp-m1","comp-m2","comp-open"]):
    row.paste(Image.open(S+nm+".png"),(i*780,0))
row.save(S+"mouthrow.png")
