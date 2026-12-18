"""r6 174..203 against r5 198..227 from the files: what differs besides the cup"""
import cv2,numpy as np
a=cv2.VideoCapture('video/s1r6/S1-00-r6.mp4'); b=cv2.VideoCapture('video/s1r5/S1-00-r5.mp4'); A=[];B=[]
for v,l in((a,A),(b,B)):
    while 1:
        ok,i=v.read()
        if not ok: break
        l.append(i)
print(len(A),len(B))
for f in(174,180,186,188,189,195,203):
    d=np.abs(A[f-120].astype(float)-B[f-120+24]).mean(2); print(f,'cup corner %.1f | below the cup %.2f | words and sheet %.2f | top right %.2f'%(d[:560,:620].mean(),d[620:].mean(),d[640:1700,180:960].mean(),d[:560,700:].mean()))
Y=np.array([cv2.cvtColor(cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float) for i in A]); bx=np.array([[[y[r*96:r*96+96,c*90:c*90+90].mean() for c in range(3)] for r in range(5)] for y in Y])
def turns(x,th):
    n=[];s=0;e=x[0]
    for i,y in enumerate(x):
        if s==0:
            if abs(y-x[0])>th: s=np.sign(y-x[0]);e=y;n.append(i)
        elif (y-e)*s>0: e=y
        elif abs(y-e)>th: s=-s;e=y;n.append(i)
    return n
w=lambda t:max([sum(a<=b<a+30 for b in t) for a in t] or [0])
print('changes of 10 % of white inside a second: whole frame',w(turns(Y.mean((1,2)),25.5)),'worst box',max(w(turns(bx[:,r,c],25.5)) for r in range(5) for c in range(3)))
