import sys; sys.path.insert(0,'projects/reel17-website/board/work/mo')
import feat as F
from PIL import Image
F.feat(F.Q+'S1-07-fin',F.M+'f07-raw',F.M+'b07',(657,660),(142,140)); Image.open(F.M+'b07.png').crop((460,470,860,922)).resize((800,904),3).save(F.M+'face-E.png')
