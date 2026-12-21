"""E2 rain at 2x: the art agent's rain (board/work-s2r3b/rain.py, seed 16, same streaks and strengths) drawn natively at 2x
and split in two layers: falling streaks, and runnels that creep on the glass."""
import numpy as np, cv2
H,W=1672,941; Z=2; rng=np.random.default_rng(16); T=np.zeros((H*Z,W*Z),np.float32)
P=lambda x,y:(int(round(x*Z*16)),int(round(y*Z*16)))
for k in range(1400):
    x=rng.uniform(0,W);y=rng.uniform(0,H);L=rng.uniform(30,70);a=rng.uniform(.25,.55);dx=L*.12
    for yy in (y-H,y,y+H):
        for xx in (x-W,x): cv2.line(T,P(xx,yy),P(xx+dx,yy+L),a,2,cv2.LINE_AA,4)
R=np.zeros_like(T)
for k in range(40):
    x=rng.uniform(0,W);y=rng.uniform(0,H);L=rng.uniform(80,200);a=rng.uniform(.15,.3)
    pts=[(x+3*np.sin(t/15+k),y+t) for t in np.arange(0,L,4)]
    for off in (-H,0,H): cv2.polylines(R,[np.array([[int(q*Z),int((r+off)*Z)] for q,r in pts],np.int32)],False,a,3,cv2.LINE_AA)
np.savez_compressed('video/s2r3b/work/rain2x.npz',T=T,R=np.clip(R,0,1)); print(T.mean(),R.mean())
