import cv2
def cr(n,o,x,y,w,h,W,H): cv2.imwrite(f'work-s4/{o}.png',cv2.resize(cv2.imread(f'work-s4/{n}.png')[y:y+h,x:x+w],(W,H),interpolation=cv2.INTER_CUBIC))
cr('B1','f1',240,130,320,320,1024,1024)     # his head, picture 1
cr('B3','f3',150,250,520,520,1024,1024)     # his face, the close
