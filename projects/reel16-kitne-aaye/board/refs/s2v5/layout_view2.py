from PIL import Image, ImageDraw
W,H=941,1672; X=lambda p:int(p*W/100); Y=lambda p:int(p*H/100)
im=Image.new('RGB',(W,H),(226,170,128)); d=ImageDraw.Draw(im); O=(40,25,20)
def P(pts,c): d.polygon(pts,fill=c); d.line(pts+[pts[0]],fill=O,width=4)
# arch opening (lobby, a little dimmer)
P([(X(2),Y(56)),(X(2),Y(14)),(X(10),Y(6)),(X(30),Y(3)),(X(48),Y(6)),(X(58),Y(14)),(X(58),Y(56))],(190,140,118))
d.line([(X(2),Y(14)),(X(10),Y(6)),(X(30),Y(3)),(X(48),Y(6)),(X(58),Y(14)),(X(58),Y(56))],fill=(255,215,150),width=30)
P([(X(2),Y(52)),(X(57),Y(52)),(X(57),Y(56)),(X(2),Y(56))],(175,128,110))  # lobby floor
# almirah 6-27 %, top 16 %
P([(X(6),Y(16)),(X(27),Y(16)),(X(27),Y(52)),(X(6),Y(52))],(125,130,95)); d.line([(X(16.5),Y(16)),(X(16.5),Y(52))],fill=O,width=3)
# bat flat on top, toe left, blue handle right over the edge
P([(X(7),Y(14.3)),(X(22),Y(14.3)),(X(22),Y(15.9)),(X(7),Y(15.9))],(225,200,150)); P([(X(7),Y(14.3)),(X(9),Y(14.3)),(X(9),Y(15.9)),(X(7),Y(15.9))],(245,245,240))
P([(X(22),Y(14.8)),(X(30),Y(14.8)),(X(30),Y(15.5)),(X(22),Y(15.5))],(40,60,140))
# his door 40-54 %, half open, cream wall in gap
P([(X(40),Y(13)),(X(54),Y(13)),(X(54),Y(52)),(X(40),Y(52))],(120,60,30)); P([(X(41.5),Y(14.5)),(X(52.5),Y(14.5)),(X(52.5),Y(52)),(X(41.5),Y(52))],(250,215,165))
P([(X(46),Y(15.5)),(X(52.5),Y(14.5)),(X(52.5),Y(52)),(X(46),Y(53))],(150,75,30))
# hall wall right: picture, curtain, window high at far right
P([(X(64),Y(10)),(X(75),Y(9)),(X(75),Y(25)),(X(64),Y(25.5))],(150,90,50)); P([(X(65.5),Y(11)),(X(73.5),Y(10.3)),(X(73.5),Y(24)),(X(65.5),Y(24.4))],(235,160,170))
P([(X(80),Y(0)),(X(88),Y(0)),(X(88),Y(38)),(X(80),Y(38))],(240,225,190))
P([(X(88),Y(0)),(X(100),Y(0)),(X(100),Y(34)),(X(88),Y(34))],(150,90,170)); P([(X(88),Y(22)),(X(100),Y(22)),(X(100),Y(34)),(X(88),Y(34))],(230,140,150))
# hall floor + rug beyond the table's far end
P([(X(0),Y(56)),(X(100),Y(56)),(X(100),Y(100)),(X(0),Y(100))],(190,135,110))
P([(X(0),Y(57)),(X(76),Y(57)),(X(100),Y(80)),(X(100),Y(100)),(X(0),Y(100))],(235,170,120))
# sofa: back, seat, near arm at the right edge
Yl=(232,165,30); Yd=(205,140,20)
P([(X(84),Y(40)),(X(100),Y(38)),(X(100),Y(58)),(X(84),Y(56))],Yd)
P([(X(76),Y(55)),(X(100),Y(57)),(X(100),Y(72)),(X(79),Y(68))],Yl)
P([(X(74),Y(52)),(X(82),Y(52)),(X(86),Y(84)),(X(78),Y(86))],Yd)
# tabletop: far end 58 % a little right of centre, near end out at the bottom
P([(X(30),Y(58)),(X(74),Y(58)),(X(74),Y(60.5)),(X(30),Y(60.5))],(70,35,22))
P([(X(31),Y(60.5)),(X(34),Y(60.5)),(X(34),Y(66)),(X(31),Y(66))],(70,35,22))
P([(X(30),Y(58)),(X(74),Y(58)),(X(112),Y(100)),(X(-12),Y(100))],(120,62,38))
P([(X(30),Y(58)),(X(74),Y(58)),(X(74),Y(60.5)),(X(30),Y(60.5))],(70,35,22))
P([(X(0),Y(62)),(X(26),Y(62)),(X(4),Y(88)),(X(0),Y(88))],(225,160,115))
# lamp pool
pool=Image.new('L',(W,H),0); ImageDraw.Draw(pool).ellipse((X(25),Y(52),X(80),Y(70)),fill=70)
from PIL import ImageFilter; pool=pool.filter(ImageFilter.GaussianBlur(40))
im=Image.composite(Image.new('RGB',(W,H),(255,200,110)),im,pool)
im.save('layout-view2.png')
