from lib import *; from PIL import Image
W,H=3344,1882; o=Image.new('RGB',(W,H),BG); G=lambda f:flat_bg(Image.open(f).convert('RGB'))
for i,k in enumerate('abcd'): o.paste(G(f'ld-{k}-e.png').resize((816,1224),Image.LANCZOS),(16+i*832,12))
o.paste(G('ld-e-t1.png').resize((1084,610),Image.LANCZOS),(420,1256)); o.paste(G('ld-dm-t1.png').resize((1084,610),Image.LANCZOS),(1840,1256))
save(o,'desk-poses-final.png')
