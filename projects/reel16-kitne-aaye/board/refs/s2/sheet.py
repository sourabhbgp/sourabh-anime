from PIL import Image, ImageDraw, ImageFont
F='../../frames/'; H=620
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',26)
rows=[[('S1-props','S2-cup'),('S1-mummy-evening','S2-mummy-chai')],[('S1-papa-evening','S2-papa-kurta'),('S1-02','S2-hall-left'),('S1-hall-evening','S2-hall-right')]]
out=[]
for r in rows:
    ims=[]
    for a,b in r:
        for n,t in ((a,'scene 1: '),(b,'SCENE 2: ')):
            i=Image.open(F+n+'.png').convert('RGB'); ims.append((i.resize((i.width*H//i.height,H)),t+n,t[0:5]=='SCENE'))
    w=sum(i.width+16 for i,_,_ in ims)+16; s=Image.new('RGB',(w,H+60),(28,28,30)); d=ImageDraw.Draw(s); x=16
    for i,t,new in ims: s.paste(i,(x,46)); d.text((x,10),t,font=f,fill=(255,205,80) if new else (170,170,170)); x+=i.width+16
    out.append(s)
W=max(s.width for s in out); S=Image.new('RGB',(W,sum(s.height for s in out)),(28,28,30)); y=0
for s in out: S.paste(s,(0,y)); y+=s.height
S.save('../../preview/s2-refs-sheet.png'); print(S.size)
