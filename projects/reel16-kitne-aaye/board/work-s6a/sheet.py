"""sheet.py: ../preview/s6a-sheet.png, S6-1 in film order (needs PIL: .venv-voice)."""
from PIL import Image,ImageDraw,ImageFont; import textwrap,ast
src=open('film.py').read(); a=src.index('STILLS=['); STILLS=ast.literal_eval(src[a+7:src.index("one every 3 s.')]")+len("one every 3 s.')]")])
F=lambda s:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s); w,h,g,t=186,331,10,196; n=8
o=Image.new('RGB',(n*(w+g)+g,54+2*(h+t+g)),(24,24,28)); d=ImageDraw.Draw(o); d.text((g,14),'Reel 16, scene 6, picture 1, the bed: 9.2 s. Seconds of the picture. Under each: the face that acts, larger.',font=F(20),fill='white')
for i,(s,_,a,name,line) in enumerate(STILLS):
    x,y=g+i%n*(w+g),54+i//n*(h+t+g); im=Image.open(f'film2x/{s}.png').convert('RGB'); o.paste(im.resize((w,h),Image.LANCZOS),(x,y))
    box=(1310,745,1670,944) if s[5:] in('11a','11b','12') else (600,1700,1460,2176) if s.endswith('13') else None if s.endswith('01') else (400,770,978,1090)
    if box: o.paste(im.crop(box).resize((w,103),Image.LANCZOS),(x,y+h+2))
    yy=y+h+110
    for l in textwrap.wrap((a if isinstance(a,str) else f'{a:.2f}')+'  '+name,27)[:3]: d.text((x,yy),l,font=F(13),fill=(255,214,120)); yy+=15
    for l in textwrap.wrap(line,33)[:3]: d.text((x,yy),l,font=F(11),fill=(215,215,220)); yy+=13
o.save('../preview/s6a-sheet.png'); print(o.size)
