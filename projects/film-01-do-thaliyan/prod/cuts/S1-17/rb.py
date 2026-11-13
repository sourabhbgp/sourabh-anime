import sys
from rembg import new_session, remove
from PIL import Image
s=new_session('isnet-anime')
for n in sys.argv[1:]:
    im=Image.open('prod/cuts/S1-17/%s.png'%n).convert('RGB').resize((1672,941),Image.LANCZOS)
    m=remove(im,session=s,only_mask=True); m.save('prod/cuts/S1-17/rb-%s.png'%n); print(n,m.size)
