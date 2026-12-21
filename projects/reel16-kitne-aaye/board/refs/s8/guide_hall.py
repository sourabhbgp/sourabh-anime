"""rough collage: where everything sits in S8-hall-day. Codex redraws it clean."""
from PIL import Image, ImageDraw
W,H=941,1672
a=Image.open('../../frames/S0-hall-sofa-day.png').convert('RGB'); g=Image.open('guide-hall0.png').convert('RGB'); d=ImageDraw.Draw(g)
wall=(203,190,174)
fx=lambda x:.56*W+(x-490)*1.14
fy=lambda y:.48*H+(y-.4715*1671)*1.14
# wall to the top, no ceiling, no lamp, no flower picture
d.rectangle((fx(172),0,W,fy(358)),fill=wall); d.rectangle((fx(240),0,fx(405),fy(600)),fill=wall); d.rectangle((fx(800),fy(250),W,fy(900)),fill=wall)
# cushion out of Papa's seat
sofa=(178,130,40); d.rectangle((fx(600),fy(676),fx(735),fy(772)),fill=sofa)
# side table out: floor and sofa end
fl=(176,156,144); d.rectangle((0,fy(688),fx(168),fy(1010)),fill=fl); d.rectangle((fx(168),fy(800),fx(300),fy(890)),fill=(160,115,35)); d.rectangle((0,fy(890),W,H),fill=fl)
# rug and table, bigger: table top 34..92 across, 58..63 down
k=.58*W/(686-319)
rug=a.crop((95,905,910,1060)).resize((round(815*k),round(155*k)),3); g.paste(rug,(round(.34*W-(319-95)*k),round(.58*H+(905-861)*k)))
t=a.crop((319,860,687,1013)).resize((round(368*k),round(153*k)),3); m=Image.new('L',t.size,0); md=ImageDraw.Draw(m)
md.polygon([(35*k,0),(338*k,0),(368*k,50*k),(368*k,60*k),(0,60*k),(0,50*k)],fill=255)
for x0,x1,y1 in ((12,36,153),(36,52,108),(310,332,108),(331,353,153)): md.rectangle((x0*k,55*k,x1*k,y1*k),fill=255)
md.rectangle((12*k,55*k,353*k,76*k),fill=255)
g.paste(t,(round(.34*W),round(.58*H)),m)
# arch + door through it
d.rectangle((0,0,.20*W,fy(690)),fill=wall); d.rectangle((.10*W,fy(676),fx(168),fy(700)),fill=wall); d.rectangle((0,.14*H,.09*W,.50*H),fill=(150,135,128))
d.line((.095*W,.14*H,.095*W,.50*H),fill=(40,30,25),width=3)
d.rectangle((0,.22*H,.062*W,.50*H),fill=(120,70,35)); d.rectangle((0,.235*H,.045*W,.50*H),fill=(200,194,186))
q=Image.open('../../frames/S2-plate.png').convert('RGB').crop((785,190,1163,410)); h=round(165*220/378); q=q.resize((165,h),3); m=Image.new('L',q.size,0); ImageDraw.Draw(m).ellipse((2,4,163,h-3),fill=255)
g.paste(q,(round(.81*W-82),round(.60*H-h/2-6)),m)
g.save('guide-hall.png')
