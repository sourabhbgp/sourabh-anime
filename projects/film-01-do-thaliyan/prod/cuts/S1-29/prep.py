"""S1-29 prep: plate (2x master) and the 1.5x crop of the master the base is drawn on."""
import sys; sys.path.insert(0,'prod/lib'); import s1lib as L, os
from PIL import Image
D='prod/cuts/S1-29/'
if not os.path.exists(D+'assets/plate.png'): L.up2('prod/masters/DOOR-M.png', D+'assets/plate.png')
CROP=(557,150,1672,777)
m=Image.open('prod/masters/DOOR-M.png').convert('RGB')
m.crop(CROP).resize((1672,941),Image.LANCZOS).save(D+'crop-master.png')
print(Image.open(D+'assets/plate.png').size)
