import cv2,numpy as np
F='../../../board/frames/'
C={'c01':('S1-01',(250,400,690,840)),'c01p':('S1-01',(670,190,900,420+0)),
   'c02p':('S1-02',(590,410,820,640)),'c02m':('S1-02',(410,400,600,590)),'c02b':('S1-02',(95,415,325,645)),'c02s':('S1-02',(20,960,250,1190)),
   'c03':('S1-03',(170,430,570,830)),'c03bg':('S1-03',(540,170,941,571)),'c03w':('S1-03',(440,680,660,900-0))}
if __name__=='__main__':
    for n,(f,(x,y,X,Y)) in C.items():
        im=cv2.imread(F+f+'.png')[y:Y,x:X]; assert im.shape[0]==im.shape[1],n; cv2.imwrite(n+'.png',cv2.resize(im,(1254,1254),interpolation=cv2.INTER_LANCZOS4))
    t=[cv2.resize(cv2.imread(n+'.png'),(560,560),interpolation=cv2.INTER_AREA) for n in C]; cv2.imwrite('/private/tmp/claude-501/s/475202814710/scratchpad/crops.png',np.vstack([np.hstack(t[i:i+3]) for i in (0,3,6)]))
