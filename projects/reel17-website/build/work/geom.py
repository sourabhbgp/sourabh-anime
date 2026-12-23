"""Camera and picture placement, all in plate pixels (plate-room.png, 1080x1920)."""
import math
SCR=(32.1,655.3,485.5,902.1)            # big screen glass on the plate
Z0=5236.4/(SCR[2]-SCR[0])               # zoom at which the film fills the frame
PX=(-2078.2-32.1*Z0)/(1-Z0); PY=(-81.8-655.3*Z0)/(1-Z0)   # one fixed point for the whole pull back
MON=2.16; MONY=334                      # S1-01 = plate*2.16, y offset 334
def ss(a,b,t):
    u=min(1,max(0,(t-a)/(b-a))); return u*u*u*(u*(6*u-15)+10)
if __name__=='__main__':
    print('Z0',Z0,'fixed',PX,PY)
    print('film left/right',Z0*(212.1-PX)+PX, Z0*(305.6-PX)+PX, 'top/bottom',Z0*(662.4-PY)+PY,Z0*(828.6-PY)+PY)
