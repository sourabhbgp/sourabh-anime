"""n33 (fist to n34) and n55 (2-05 to n56) on the locked night picture. work/mid/."""
import sys, io, contextlib; sys.path.insert(0,'video/s6door/work')
with contextlib.redirect_stdout(io.StringIO()): from prep_arm import *
Z=[(40,190),(110,170),(280,220),(450,80),(560,30),(760,30),(765,350),(700,420),(640,520),(440,540),(420,590),(300,600),(240,650),(120,650),(128,560),(110,430),(80,330)]
wr(O+'n33.png',paste('n33-1',rd('2-03'),NIGHT,Z)); wr(O+'n55.png',paste('n55-1',rd('2-05'),NIGHT,Z))
