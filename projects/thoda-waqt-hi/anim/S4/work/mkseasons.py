"""Season plates from day.png: register the Codex edit, paste only the glass (and, for winter, the bed) back.
usage: mkseasons.py monsoon|winter"""
import sys; sys.path.insert(0,'.')
from reg import phase, gray
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
name=sys.argv[1]
day=np.asarray(Image.open('day.png').convert('RGB')).astype(np.float32)
raw=np.asarray(Image.open(f'{name}-raw.png').convert('RGB').resize((941,1672),Image.LANCZOS)).astype(np.float32)
H,W=day.shape[:2]
def edges(x):
    g=gray(x); g=g/(nd.gaussian_filter(g,20)+8); g=nd.gaussian_filter(g,1.2); return np.hypot(nd.sobel(g,1),nd.sobel(g,0))
ed=edges(day)
# global shift measured on the room only (glass and bed change)
glass=np.asarray(Image.open('glass-mask.png'))>127
dx,dy=phase(ed,edges(raw)); print('global shift',round(dx,2),round(dy,2))
reg=nd.shift(raw,(-dy,-dx,0),order=3,mode='nearest').clip(0,255)
er=edges(reg)
boxes={'fan':(300,0,941,220),'rod+curtaintop':(120,120,360,420),'curtain-low':(180,600,300,960),'shelf':(0,190,200,690),
 'winframe-top':(340,280,660,380),'winframe-bottom':(280,880,660,960),'winframe-right':(590,300,660,940),'grille-mid':(430,400,500,900),
 'tubelight':(790,350,941,420),'print':(730,470,890,720),'headboard':(660,840,941,920),'lamp':(15,875,245,1285),'bottle':(240,1110,330,1330),
 'chair':(415,1190,735,1520),'laptop':(130,1300,460,1460),'books':(0,1420,270,1672),'rug':(730,1350,941,1560)}
worst=0
for n,(x0,y0,x1,y1) in boxes.items():
    s=phase(ed[y0:y1,x0:x1],er[y0:y1,x0:x1]); m=max(abs(s[0]),abs(s[1])); worst=max(worst,m)
    print(f'{n:16s} dx {s[0]:+.2f} dy {s[1]:+.2f}', 'FAIL' if m>2 else '')
print('LANDMARKS WORST',round(worst,2),'PASS' if worst<=2 else 'FAIL')
mask=glass.copy()
# leaves of the day tree left between the curtain edge and the glass mask (green in day.png, never curtain/frame)
near=nd.binary_dilation(glass,structure=np.ones((3,31)))&~glass
R,G,B=day[...,0],day[...,1],day[...,2]
green=near&(G>R+12)&(G>B+8)
green=nd.binary_dilation(green,iterations=1)&near&~((R>150)&(B>150))
print('leaf px added',int(green.sum()))
mask|=green
if name=='winter':
    # bed: where the edit really changed (blue sheet / off-white quilt -> maroon), inside the bed zone only
    zone=Image.new('L',(W,H),0)
    ImageDraw.Draw(zone).polygon([(0,1000),(470,980),(660,960),(660,900),(941,900),(941,1440),(700,1440),(560,1420),(0,1230)],fill=255)
    zone=np.asarray(zone)>0
    d=np.abs(nd.gaussian_filter(reg,(1,1,0))-nd.gaussian_filter(day,(1,1,0))).max(2)
    bed=(d>45)&zone
    bed=nd.binary_opening(bed,iterations=1)
    lab,n=nd.label(bed); sz=nd.sum(bed,lab,range(1,n+1)); bed=np.isin(lab,1+np.where(sz>400)[0])
    bed=nd.binary_closing(bed,iterations=3); bed=nd.binary_fill_holes(bed)
    bed=nd.binary_dilation(bed,iterations=2)&zone
    # the old folded quilt stood higher than the razai: take the raw's wall/razai over its whole top band
    qz=Image.new('L',(W,H),0); ImageDraw.Draw(qz).polygon([(20,1035),(590,1035),(590,1120),(20,1120)],fill=255)
    qz=np.asarray(qz)>0
    bed|=qz                            # the whole band (raw is registered within 1 px there)
    rows=bed[:,8]; bed[:,:8]|=rows[:,None]   # reach the left frame edge
    print('bed px',int(bed.sum()))
    Image.fromarray((bed*255).astype(np.uint8)).save('bed-mask-winter.png')
    mask|=bed
# alpha: 1 deep inside, feathered only INWARD (outside the mask stays exactly day.png)
dist=nd.distance_transform_edt(mask)
a=np.clip(dist/2.0,0,1)[...,None].astype(np.float32)
out=day*(1-a)+reg*a
out=out.round().clip(0,255).astype(np.uint8)
outside=~mask
diff=np.abs(out.astype(int)-day.round().astype(int)).max(2)
print('diff outside mask max',int(diff[outside].max()),'px changed outside',int((diff[outside]>0).sum()))
assert diff[outside].max()==0
Image.fromarray(out).save(f'{name}.png')
vis=out.astype(np.float32).copy(); e=mask&~nd.binary_erosion(mask,iterations=1); vis[e]=[255,0,255]
Image.fromarray(vis.astype(np.uint8)).save(f'qa/{name}-maskedge.png')
print('saved',name+'.png')
