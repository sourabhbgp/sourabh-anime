import cv2
S='/private/tmp/claude-501/s/297108560245/scratchpad/'; R=440
f=lambda n,x,y,w:cv2.resize(cv2.imread(f'work-s4/out/final/{n}.png')[y:y+w,x:x+w],(R,R),interpolation=cv2.INTER_CUBIC)
r=[('S4-1a',190,820,370),('S4-1e',540,1080,400),('S4-1f',540,1080,400),('S4-1i',250,1030,240),('S4-1i',700,1080,240),('S4-2a',200,1240,260),
('S4-2b',200,1240,260),('S4-2f',220,1240,260),('S4-4a',10,1350,320),('S4-4b',30,1350,320),('S4-4i',30,1350,320),('S4-5a',0,860,400),
('S4-2h',470,970,360),('S4-2g',250,700,240),('S4-5b',60,880,200),('S4-1h',370,270,200),('S4-3h',300,900,500),('S4-3l',600,640,341)]
im=[f(*a) for a in r]; cv2.imwrite(S+'hands.png',cv2.vconcat([cv2.hconcat(im[i:i+6]) for i in (0,6,12)]))
