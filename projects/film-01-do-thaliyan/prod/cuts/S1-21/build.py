"""S1-21 (HIGH-N, 3.0 s): CAM. One flat plate, one slow centred pull 1.15 to 1.00; bulb glow breathing, two moth specks."""
import sys, shutil; sys.path.insert(0,'prod/cuts/g2'); import comp
from PIL import Image
A=comp.assets('S1-21'); Image.open('prod/cuts/g2/plates/HIGH-N-2x.png').convert('RGB').save(A+'/plate.jpg',quality=95)
C={'dur':3.0,'iw':3344,'ih':1882,'plate':'plate.jpg',
   'cam':[[0,1.15*1.012,0.5,0.5],[3.0,1.00*1.012,0.5,0.5,'lin']],
   'glow':[2816,520,330,0.09],'moths':[[2790,560,60,40,0.4,13],[2850,540,45,50,2.6,10]]}
comp.build('S1-21',C)
if '--render' in sys.argv: comp.render('S1-21')
