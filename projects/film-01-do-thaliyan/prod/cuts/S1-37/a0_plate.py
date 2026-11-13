"""a0: the S1-37 plate = the whole V-FACE master, soft (background only): 1672x941, blur 4.5 (the pilot's BG-FF recipe), 2x Lanczos."""
from f7 import *
from PIL import ImageFilter
u = Image.open('prod/masters/V-FACE.png').convert('RGB').resize((1672, 941), Image.LANCZOS).filter(ImageFilter.GaussianBlur(4.5))
u.save(D + 'BG-VFACE-1672.png'); u.resize((3344, 1882), Image.LANCZOS).save(A + 'BG-VFACE.png'); print('plate ok')
