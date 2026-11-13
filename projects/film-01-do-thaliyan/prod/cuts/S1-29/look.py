import sys; sys.path.insert(0,'prod/lib'); import s1lib as L
m='render/cuts/S1-29.mp4'; o='prod/cuts/S1-29/chk/'; import os; os.makedirs(o,exist_ok=True)
L.crops(m,[14,15,17,19,22,25,28,31],[1380,130,1820,860],o+'door.jpg',cols=4)
L.crops(m,[55,56,60,64,68,83],[1480,560,1780,860],o+'step.jpg',cols=6)
L.crops(m,[73,74,80,83],[1520,190,1760,400],o+'head.jpg',cols=4)
L.strip(m,[0,15,19,25,31,55,56,60,64,74,80,83],o+'strip.jpg',k=0.33,cols=6)
