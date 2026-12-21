import sys; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
A=load('out/3-open.png'); R=load('../frames/S3-room.png'); V=load('out/2-up.png'); print(A.shape,R.shape,V.shape)
md=lambda I,x,y,r=6:np.median(I[max(y-r,0):y+r,max(x-r,0):x+r].reshape(-1,3),0).round().astype(int).tolist()
print('S3-3 wall',{(x,y):md(A,x,y) for x,y in[(40,60),(40,300),(40,500),(60,700),(900,60),(900,300),(830,420),(720,560),(780,640),(700,700),(820,740),(910,700)]})
print('S3-3 tee',md(A,560,900,4),md(A,480,1500,5)); print('S3-2 tee',md(V,420,1150),'wall',md(V,900,500),'shawl',md(V,800,1050))
g=cv2.cvtColor(R.astype(np.uint8),cv2.COLOR_RGB2HSV)
h,w=R.shape[:2]; print('room wall',{(x,y):md(R,x,y) for x,y in[(int(w*.02),int(h*.1)),(int(w*.1),int(h*.4)),(int(w*.35),int(h*.42)),(int(w*.45),int(h*.45))]})
save(np.hstack([A[:200],np.zeros((200,20,3)),cv2.resize(R[int(h*.05):int(h*.28),int(w*.13):int(w*.49)],(941,400),interpolation=3)[100:300]]),'/private/tmp/claude-501/s/456546152358/scratchpad/m.png')
