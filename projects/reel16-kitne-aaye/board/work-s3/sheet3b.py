import re,textwrap
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
src=open('place3b.py').read(); C=eval(src[src.index("C=[")+2:src.index("\nF=[")])
B='../'; f=lambda s,b=0:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',s)
W,Hh,N=300,533,9; rows=[]
HEAD={'S3-1':'S3-1  0.00 to 2.80  his own eyes on the desk. Papa off screen: "Ab so jao, Sourabh." (1.50)','S3-2':'S3-2  2.80 to 11.00  tight, from above. "Papa... agar nahi hua toh?" / "Aisa sochte bhi nahi." / "Tum kar loge."','S3-3':'S3-3  11.00 to 13.60  from the door side. No words.'}
im=lambda s:Image.open(f'out/{s}.png' if s[0]=='1' else f'out-fix/{s}.png').convert('RGB').resize((W,Hh),Image.LANCZOS)
tot=60+sum(50+((len(L)+N-1)//N)*(Hh+112) for _,L in C); S=Image.new('RGB',(N*(W+12)+12,tot),(250,249,246)); d=ImageDraw.Draw(S); d.text((12,14),'Reel 16, scene 3: the frames in film order (13.6 s), after the check',fill=(20,20,20),font=f(26,1)); y=60
for c,L in C:
    d.text((12,y+10),HEAD[c],fill=(20,20,20),font=f(21,1)); y+=50
    with ThreadPoolExecutor(6) as ex: T=list(ex.map(lambda x:im(x[0]),L))
    for i,(s,n,t) in enumerate(L):
        x=12+(i%N)*(W+12); yy=y+(i//N)*(Hh+112); S.paste(T[i],(x,yy)); d.text((x,yy+Hh+4),f'{c}{chr(97+i)}  {n}'[:40],fill=(20,20,20),font=f(14,1))
        for j,l in enumerate(textwrap.wrap(t,38)[:4]): d.text((x,yy+Hh+23+j*17),l,fill=(80,80,80),font=f(13))
    y+=((len(L)+N-1)//N)*(Hh+112)
S.save('../preview/.s3.tmp.png'); __import__('os').replace('../preview/.s3.tmp.png','../preview/s3-sheet.png'); print(S.size)
