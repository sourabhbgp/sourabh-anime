import cv2, numpy as np
def woodmask(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(float)
    return ((hsv[...,0]>=4)&(hsv[...,0]<=22)&(hsv[...,1]>110)&(hsv[...,2]>70)&(hsv[...,2]<240)).astype(float)
def around(p, c, w, th):
    i=c
    a=c; b=c
    while a>c-w and p[a-1]>th: a-=1
    while b<c+w and p[b+1]>th: b+=1
    return a,b
def probe(path, vx, hy, span_y, span_x, th=0.6):
    im=cv2.imread(path); m=woodmask(im)
    pc=m[span_y[0]:span_y[1]].mean(0); pr=m[:,span_x[0]:span_x[1]].mean(1)
    for x in vx:
        c=int(np.argmax(pc[x-12:x+13]))+x-12; print(' v',x,'->',around(pc,c,60,th), 'peak %.2f'%pc[c])
    for y in hy:
        c=int(np.argmax(pr[y-12:y+13]))+y-12; print(' h',y,'->',around(pr,c,60,th), 'peak %.2f'%pr[c])
if __name__=="__main__":
  print("w")
  probe("build/up-s78/S9-window.png",[323,619,918,959,1281,1537],[1001,1370,1731,2179],(1010,2170),(330,1530))
