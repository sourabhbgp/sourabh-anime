"""breath2.py: the r1 breath (video/s6bed/work/breath.py), with the whole bat in front and still. Cloth just above the blade does not rise, so the bat's edge is never pulled."""
import sys; sys.path.insert(0,'video/s6bed/work'); import breath as B, numpy as np
from breath import X0,Y0,X1,Y1,lift
f32=np.float32; C=f32([821,2136]); s=.575; an=np.deg2rad(22.); u=f32([np.cos(an),-np.sin(an)]); r=f32([np.sin(an),np.cos(an)])
P=f32([(114,96),(68,165),(63,955),(265,955),(262,165),(214,96)])/.8+f32([800,2150])
BAT=np.stack([C+s*((x-1006)*r-(y-2271)*u) for x,y in P])                       # the blade's outline on the still
_c=BAT.mean(0); GROW=BAT+np.sign((BAT-C)@r)[:,None]*4*r+np.where(((BAT-C)@u>-60)[:,None],4*u,0)
if len(B.FRONT)==1:
    B.FRONT.append([tuple(p) for p in GROW]); B.FRONT.append([(822,2166),(838,2167),(873,2150.5),(922,2132),(971,2113.5),(960,2100),(820,2150)])       # the blade; the handle's lower outline
    top=[tuple(BAT[1]*(1-t)+BAT[2]*t-14*r) for t in (0,.12,.25,.4,.55,.7)]
    B.PT[:]=[p for p in B.PT if not (p[2]>0 and p[1]>2000 and p[0]<800 and (np.dot(f32(p[:2])-C,r)>-95))]+[(x,y,0) for x,y in top]+[tuple(BAT[0]-10*r)+(0,)]
prep=B.prep
