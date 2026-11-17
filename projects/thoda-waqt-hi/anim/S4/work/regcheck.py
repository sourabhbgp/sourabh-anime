"""Register a relight onto the NIGHT base and check the 2 px rule. usage: regcheck.py raw.png out.png"""
import sys; sys.path.insert(0,'.')
from reg import phase, gray
import numpy as np
from PIL import Image
from scipy import ndimage as nd
base=np.asarray(Image.open('night-base.png').convert('RGB')).astype(np.float32)
raw=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((941,1672),Image.LANCZOS)).astype(np.float32)
def edges(x):
    g=gray(x); g=g/(nd.gaussian_filter(g,20)+8)   # local contrast so light changes matter less
    g=nd.gaussian_filter(g,1.2); return np.hypot(nd.sobel(g,1),nd.sobel(g,0))
eb=edges(base)
dx,dy=phase(eb,edges(raw)); print('global shift',round(dx,2),round(dy,2))
reg=nd.shift(raw,(-dy,-dx,0),order=3,mode='nearest').clip(0,255)
er=edges(reg)
boxes={'fan':(300,0,941,220),'rod+curtaintop':(120,120,360,420),'curtain-low':(180,600,300,960),'shelf':(0,190,200,690),'cork':(0,710,170,960),
 'winframe-top':(340,280,660,380),'winframe-bottom':(280,880,660,960),'tubelight':(790,350,941,420),'print':(730,470,890,720),
 'headboard':(660,840,941,1000),'pillow':(650,890,941,1030),'quilt':(40,1040,580,1220),'lamp':(15,875,245,1285),'bottle':(240,1110,330,1330),
 'glass':(330,1230,412,1360),'chair':(415,1190,735,1520),'laptop':(130,1300,460,1460),'books':(0,1420,270,1672),'headphones':(280,1460,560,1620),'rug':(730,1350,941,1560),'bedside':(690,1250,941,1480)}
worst=0
for n,(x0,y0,x1,y1) in boxes.items():
    s=phase(eb[y0:y1,x0:x1],er[y0:y1,x0:x1]); m=max(abs(s[0]),abs(s[1])); worst=max(worst,m)
    print(f'{n:16s} dx {s[0]:+.2f} dy {s[1]:+.2f}', 'FAIL' if m>2 else '')
print('WORST',round(worst,2),'PASS' if worst<=2 else 'FAIL')
Image.fromarray(reg.round().astype(np.uint8)).save(sys.argv[2])
