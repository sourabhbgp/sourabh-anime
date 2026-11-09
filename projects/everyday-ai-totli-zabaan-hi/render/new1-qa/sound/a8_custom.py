import cv2, numpy as np, sys
P='/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi'
name,a,b,step=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); mark=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else []
crop=[int(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else None   # x,y,w,h in 1080x1920
want=list(range(a,b+1,step)); cap=cv2.VideoCapture(f'{P}/render/film-NEW1.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES,max(0,a-30)); i=max(0,a-30); got={}
# decode sequentially from a-30 (seek to keyframe may be inaccurate: verify via sequential from 0 if needed)
cap=cv2.VideoCapture(f'{P}/render/film-NEW1.mp4'); i=0
while i<=b:
    ok,im=cap.read()
    if not ok: break
    if i in want:
        if crop: x,y,w,h=crop; im=im[y:y+h,x:x+w]
        s=216/im.shape[1]; im=cv2.resize(im,(216,int(im.shape[0]*s)),interpolation=cv2.INTER_AREA)
        cv2.rectangle(im,(0,0),(100,30),(0,0,0),-1); cv2.putText(im,str(i),(5,24),cv2.FONT_HERSHEY_SIMPLEX,0.75,(0,255,255),2)
        if i in mark: cv2.rectangle(im,(1,1),(im.shape[1]-2,im.shape[0]-2),(0,0,255),4)
        got[i]=im
    i+=1
t=[got[k] for k in want]; 
while len(t)%7: t.append(np.zeros_like(t[0]))
rows=[np.hstack(t[r:r+7]) for r in range(0,len(t),7)]
cv2.imwrite(f'{P}/render/new1-qa/sound/strips/{name}.png',np.vstack(rows))
