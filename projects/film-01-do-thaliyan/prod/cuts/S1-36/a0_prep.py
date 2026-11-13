import sys; sys.path.insert(0,'prod/lib')
import s1lib as L
from PIL import Image
D='prod/cuts/S1-36/'
L.up2('prod/masters/OTS.png', D+'assets/plate.png')
M=Image.open('prod/masters/OTS.png').convert('RGB')
CM=(300,260,680,935); CA=(1230,180,1560,766)
M.crop(CM).resize((941,1672),Image.LANCZOS).save(D+'src/crop-milk.png')
M.crop(CA).resize((941,1672),Image.LANCZOS).save(D+'src/crop-door.png')
F=Image.open(D+'chk/s129-last.png').convert('RGB')
F.crop((1440,170,1830,860)).save(D+'src/s129-amma.png')
FF=Image.open('prod/pilots/s1-38-40/FF-base.png').convert('RGB')
FF.crop((700,150,1450,941)).save(D+'src/ff-face.png')
S=Image.open('prod/look/MILKMAN-colour-sheet.png').convert('RGB')
S.crop((1040,0,1672,335)).save(D+'src/milk-backheads.png')
print('ok')
