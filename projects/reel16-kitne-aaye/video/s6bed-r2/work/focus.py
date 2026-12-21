"""focus.py: the first second the lens is on the bat: all that lies BEHIND the child and her quilt (his hand, the ball, kurta, shawl, the bed behind) is soft and darker; it comes sharp in the first half of the pull back.
The edge follows the drawn outline of quilt and shoulder, and her breath. Only background pixels are blurred into each other, so no yellow or grey bleeds over the edge."""
import cv2,numpy as np, breath2 as B

f32=np.float32; H,W=3344,1882
L=[(-5,2400),(60,2360),(130,2300),(160,2275),(200,2240),(240,2205),(280,2175),(320,2145),(360,2122),(385,2104),(410,2085),(445,2057),(470,2032),(500,2000),(520,1980),(550,1948),(580,1920),(600,1899),(630,1869),(660,1844),(692,1823)]       # by hand past his hand and the ball, then the ink line itself
HEAD=[(1268,1890),(1264,1830),(1264,1790),(1273,1740),(1283,1700),(1301,1660),(1341,1620),(1400,1582),(1470,1567),(1560,1571),(1640,1601),(1682,1660),(1705,1676),(1800,1696),(1835,1740),(1882,2100),(1890,2100),(1890,2500),(1240,2500),(1240,1890)]
def make(A):                                       # 1 = the child, her quilt, the bat
    xs,ys=B.B.outline(A); from scipy.interpolate import PchipInterpolator as I; l=np.float64(L); q=np.arange(-5,700.); k=xs>=700; P=np.vstack([np.c_[q,I(*l.T)(q)-1.5],np.c_[xs[k],ys[k]-2.5]]).astype(f32); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.round(np.vstack([P,[(1262,3344),(-5,3344)]])*16))],255,cv2.LINE_AA,4); m=cv2.GaussianBlur(m.astype(f32)/255,(0,0),1.)
    h=np.zeros((H,W),np.uint8); [cv2.fillPoly(h,[np.int32(p)],255) for p in (HEAD,[(1200,2300),(1890,2300),(1890,3344),(1200,3344)])]
    t=np.zeros((H,W),np.uint8); t[1686:1886,1225:1275]=255; h=np.maximum(h,t*(A.max(2)<105)); return np.maximum(m,cv2.GaussianBlur(h.astype(f32)/255,(0,0),1.3))        # the loose hairs, too
def soft(o,m,d,sig=11.,dim=.24):                   # d 1 = soft, 0 = sharp
    if d<=.004: return o
    b=(1-m)[...,None]; s=max(sig*d,.35); k=lambda i:cv2.GaussianBlur(i,(0,0),s); n=k(o.astype(f32)*b)/np.maximum(k(b[...,0]),1e-3)[...,None]; t=min(1,d/.08)                     # the last bit is a fade, so nothing snaps
    q=o*(1-t)+n*t; return (o*(1-b)+q*(1-dim*d)*b).round().clip(0,255).astype(np.uint8)
