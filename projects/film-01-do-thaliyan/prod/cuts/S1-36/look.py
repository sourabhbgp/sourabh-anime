import sys; sys.path.insert(0,'prod/lib'); import s1lib as L
from PIL import Image
D='prod/cuts/S1-36/chk/'; mp='render/cuts/S1-36.mp4'
fr=L.frames(mp,[0,59])
for f,a in fr.items(): L.save(a, D+"f%02d.png"%f)
L.crops(mp,[23,24,27,30,33,59],[0,0,620,820],D+'crops-milk.jpg',cols=3)
L.crops(mp,[31,32,59],[1360,200,1720,920],D+'crops-amma.jpg',cols=3)
L.strip(mp,[0,12,24,27,30,33,40,59],D+'strip.jpg')
