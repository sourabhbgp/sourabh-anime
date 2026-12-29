import sys,numpy as np
from hear import load
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);x=np.diff(load(f)[int(a*16000):int(b*16000)],prepend=0);h=160
e=20*np.log10(np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])+1e-6)
last=-9
for i in range(4,len(e)):
    if e[i]-e[max(0,i-4):i].min()>9 and e[i]>e.max()-14 and i-last>12:last=i;print(f"{a+i*.01:.2f} peak {e[i:i+4].max()-e.max():.0f} after .1/.25/.4: {[round(e[min(len(e)-1,i+k)]-e.max()) for k in (10,25,40)]}")
