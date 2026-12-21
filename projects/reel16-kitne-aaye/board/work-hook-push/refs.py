from PIL import Image, ImageDraw, ImageFilter
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
s=Image.open('../preview/hook-push-sheet.png').convert('RGB')
def pan(n): 
    x=12+(n%3)*462; y=12+(n//3)*812
    return s.crop((x,y,x+450,y+800)).resize((941,1672),3)
def blur(i,ells,r=34):
    m=Image.new('L',i.size,0); d=ImageDraw.Draw(m)
    for e in ells: d.ellipse(e,fill=255)
    return Image.composite(i.filter(ImageFilter.GaussianBlur(r)),i,m.filter(ImageFilter.GaussianBlur(14)))
k=941/450
blur(pan(0),[[int(v*k) for v in e] for e in [(270,310,372,425),(385,290,450,440)]]).save('st-1.png')
blur(pan(1),[[int(v*k) for v in e] for e in [(170,265,345,480),(270,340,330,430),(140,280,240,490)]]).save('st-2.png')
pan(2).crop((560,560,941,1240)).resize((762,1360),3).save('st-3.png')   # only her
pan(4).save('st-5.png'); pan(5).save('st-6.png')
# layout for 4: camera 14 cm above the tiles, 9 px = 1 cm at her depth
L=Image.new('RGB',(941,1672),(52,48,110)); d=ImageDraw.Draw(L); O=dict(outline=(0,0,0),width=5)
d.rectangle((0,1290,941,1672),fill=(44,41,98)); d.rectangle((0,1262,941,1290),fill=(30,28,70))
d.rectangle((300,390,690,1290),fill=(120,66,30),**O); d.rectangle((328,418,662,1290),fill=(250,190,140),**O)
for y in (1306,1330,1372,1446,1570): d.line((0,y,941,y),fill=(25,24,66),width=3)
for x in range(-2600,3700,420): d.line((470+(x-470)*.12,1290,x,1672),fill=(25,24,66),width=3)
d.polygon([(0,560),(92,600),(92,1330),(0,1372)],fill=(120,66,30),outline=(0,0,0)); d.polygon([(0,520),(105,565),(105,600),(0,560)],fill=(140,138,120),outline=(0,0,0))
Y=(250,220,130); K=(250,184,141)
d.line((560,1010,672,1355),fill=Y,width=62)                      # near arm, straight, behind her
d.polygon([(420,985),(585,975),(590,1350),(430,1375)],fill=Y,outline=(0,0,0))     # torso
d.line((480,1330,318,1120),fill=Y,width=92); d.line((318,1120,232,1345),fill=Y,width=72)  # thigh, shin
d.ellipse((145,1335,275,1388),fill=K,**O); d.ellipse((640,1345,745,1388),fill=K,**O)
d.ellipse((390,745,610,985),fill=K,**O); d.pieslice((388,725,640,985),180,400,fill=(60,48,52))
d.ellipse((715,1110,860,1372),fill=(190,190,196),**O)            # plate on its edge, 28 cm
d.ellipse((60,1470,160,1570),fill=(200,205,90),**O)
L.save('layout-4.png')
