import sys; sys.path.insert(0,'prod/cuts/S1-29'); from s29 import *
from PIL import Image
F=L.load(T+'base-full.png'); HR=(1335,180,1495,340); bx=cbox(*HR)
e=Image.fromarray(np.clip(F[bx[1]:bx[3],bx[0]:bx[2]],0,255).astype(np.uint8)).resize((626,626),Image.LANCZOS)
S=Image.new('RGB',(1254,1254),'white')
for i in range(4): S.paste(e,((i%2)*628,(i//2)*628))
S.save(D+'head-template.png')
