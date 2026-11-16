import sys
ts=[float(x) for x in sys.argv[1:]]
sys.argv=["x"]; sys.path.insert(0,'.')
import numpy as np
from PIL import Image
import build_motion_v1 as B
ims=[Image.fromarray(B.frame(t)).resize((540,960)) for t in ts]
sh=Image.new('RGB',(540*4,960*((len(ims)+3)//4)))
for i,im in enumerate(ims): sh.paste(im,((i%4)*540,(i//4)*960))
sh.save('work/v1/stills.png')
