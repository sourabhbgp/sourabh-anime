"""sheet.py: ../preview/s6b-sheet.png, all stills in film order with time, name and one plain line."""
from PIL import Image, ImageDraw, ImageFont; from stills import STILLS; import textwrap, os
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s); w,h,g,t=303,538,14,106; k=5; rows=[]
for c in ('S6-2','S6-3'):
    s=[x for x in STILLS if x[0][:4]==c]; rows+=[s[i:i+k] for i in range(0,len(s),k)]
o=Image.new('RGB',(k*(w+g)+g,60+len(rows)*(h+t+g)),(24,24,28)); d=ImageDraw.Draw(o); d.text((g,16),'Reel 16: S6-2 the door at night (5.2 s) and S6-3 the morning, up to the palm (4.4 s). Seconds of each picture.',font=F(25),fill='white')
for r,s in enumerate(rows):
    for i,(n,a,name,line) in enumerate(s):
        x,y=g+i*(w+g),60+r*(h+t+g); p=f'film/{n}.png'
        if os.path.exists(p): o.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(x,y))
        d.text((x,y+h+5),f'{a:.2f}  {name}',font=F(16),fill=(255,214,120)); [d.text((x,y+h+27+18*j),l,font=F(14),fill=(215,215,220)) for j,l in enumerate(textwrap.wrap(line,44)[:3])]; d.text((x,y+h+84),n,font=F(12),fill=(130,130,140))
o.save('../preview/s6b-sheet.png'); print(o.size)
