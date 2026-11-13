"""rembg (isnet-anime) figure matte at the file's own size: rb.py <in.png> <out.png> [...pairs]
Run: uv run -q --with "rembg[cpu]" --with pillow python prod/cuts/S1-29/rb.py ..."""
import sys
from rembg import new_session, remove
from PIL import Image
s=new_session('isnet-anime'); a=sys.argv[1:]
for i in range(0,len(a),2):
    im=Image.open(a[i]).convert('RGB'); remove(im.resize((im.width//2,im.height//2),Image.LANCZOS),session=s,only_mask=True).resize(im.size,Image.LANCZOS).save(a[i+1]); print(a[i+1])
