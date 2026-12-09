import sys,glob
from PIL import Image,ImageDraw,ImageFont
fs=sorted(glob.glob('s1/f*.jpg'))
W=150;H=int(W*1920/1080)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',16)
cols=14;per=cols*4
for si in range(0,len(fs),per):
    chunk=fs[si:si+per];rows=(len(chunk)+cols-1)//cols
    S=Image.new('RGB',(cols*W,rows*H),'black');d=ImageDraw.Draw(S)
    for i,f in enumerate(chunk):
        n=int(f[-8:-4]);t=(n-1)*0.5+0.25
        im=Image.open(f).convert('RGB').resize((W,H));x,y=(i%cols)*W,(i//cols)*H
        S.paste(im,(x,y));d.rectangle([x,y,x+56,y+18],fill='black');d.text((x+2,y),f'{t:.1f}',fill='yellow',font=font)
    S.save(f'sheet{si//per}.jpg',quality=85)
print(len(fs))
