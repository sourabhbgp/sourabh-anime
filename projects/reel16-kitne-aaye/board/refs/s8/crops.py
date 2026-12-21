from PIL import Image, ImageDraw
F='../../frames/'
o=lambda f:Image.open(F+f+'.png').convert('RGB')
p=o('S0-papa-45'); p.crop((782,50,1246,872)).save('src-papa-head.png'); p.crop((0,40,370,930)).save('src-papa-front.png')
h=o('H1-01'); h.crop((620,150,941,945)).resize((963,2385),3).save('src-papa-hook.png')
o('H2-01').crop((310,0,941,860)).save('src-papa-fist.png')
m=o('S0-mummy-shawl'); m.crop((30,0,500,941)).resize((940,1882),3).save('src-mummy.png')
s=o('S0-sister'); s.crop((20,50,330,900)).resize((620,1700),3).save('src-sis-front.png'); s.crop((310,160,715,900)).save('src-sis-kneel.png')
o('S5-sister-play').crop((840,30,1500,920)).save('src-sis-behind.png')
o('S5-grip').crop((14,14,922,1550)).save('src-grip.png')
o('S2-plate').crop((780,180,1170,415)).resize((1170,705),3).save('src-plate.png')
o('S1-passage-evening').crop((490,320,860,1100)).save('src-doorleaf.png')
# passage guide: approved night place moved left, bat out, wall and floor continued to the right
n=o('S5-places-night').crop((0,0,941,1672)); W,H=941,1672
wall=n.crop((0,0,380,330)); 
d=n.copy(); d.paste(n.crop((385,200,430,372)).resize((385,172),3),(0,196))  # wall over the bat
d.paste(n.crop((0,368,380,372)),(0,368))
dx=192
g=Image.new('RGB',(W,H)); g.paste(d.crop((dx,0,W,H)),(0,0))
ext=d.crop((840,0,W,H)); 
for x in range(W-dx,W,101): g.paste(ext if ((x-(W-dx))//101)%2 else ext.transpose(0),(x,0))
g.save('guide-passage.png')
# hall guide: back wall + sofa x1.13 about the seat line, table x1.49
a=o('S0-hall-sofa-day'); k=1.14
b=a.resize((round(941*k),round(1671*k)),3); g=Image.new('RGB',(W,H),(203,190,174))
g.paste(b,(round(.56*W-490*k),round(.48*H-.4715*1671*k)))
g.save('guide-hall0.png')
