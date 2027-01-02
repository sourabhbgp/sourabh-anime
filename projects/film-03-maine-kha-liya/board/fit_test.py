"""Check only: grey stand-ins at the HOME-V2 spots, projected by the block model's camera D, over the door picture."""
import math
from PIL import Image, ImageDraw
B="projects/film-03-maine-kha-liya/board/"; im=Image.open(B+"frames/S0-door.png").convert("RGB"); d=ImageDraw.Draw(im,"RGBA")
W,H=im.size; f=(W/2)/math.tan(math.radians(50)); cx,cz=-.5,1.0
def fig(E,N,z0,h,w,c):  # E out, N north (= picture left), feet z0, height h, width w
    D=E-cx; x=W/2-f*N/D; k=f/D; y=lambda z:H/2-(z-cz)*k; r=.11*k
    d.ellipse([x-r,y(z0+h),x+r,y(z0+h)+2.3*r],fill=c); d.rounded_rectangle([x-w/2*k,y(z0+h)+2.2*r,x+w/2*k,y(z0)],12,fill=c)
fig(4,-.35,0,1.70,.45,(150,40,40,170)); fig(1.4,1.2,0,.85,.5,(230,220,200,190)); fig(1.2,-1.0,.4,.88,.42,(60,60,120,170)); fig(1.55,-.72,0,.95,.3,(220,190,60,190))
im.save("/private/tmp/claude-501/s/810116122838/scratchpad/fit.png")
