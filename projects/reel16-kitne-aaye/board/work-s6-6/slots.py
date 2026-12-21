import cv2,numpy as np,json,os
D='board/work-s6-6/'; F='board/frames/'; g=np.array([230,225,226],np.float32)
def put(n,im,note):
    p=f'{F}S6-6-{n}.png'; assert not os.path.exists(p); json.dump(dict(by='r16-end',note=note,source='Codex image_gen + code'),open(f'{F}S6-6-{n}.json','w')); cv2.imwrite(f'{F}.S6-6-{n}.tmp.png',im); os.replace(f'{F}.S6-6-{n}.tmp.png',p)
def P(k): p=np.load(f'{D}c/p{k}.npy').astype(np.float32); return np.clip(p[...,:3]+g*(1-p[...,3:]),0,255).astype(np.uint8)
def tall(im): h,w=im.shape[:2]; W=h*9//16; o=np.full((h,W,3),g,np.uint8); x=(W-w)//2; o[:,x:x+w]=im; return o
put('01',cv2.imread(D+'mid-1-2x.png'),'drawn on from his last face, for the sharp pull back'); put('02',cv2.imread(D+'stand-1-2x.png'),'the same man whole')
put('03',np.hstack([P(k) for k in ('2','25','3')]),'three drawings of the way down, one locked head'); put('04',tall(P('35')),'just before the tile'); put('05',tall(P('5')),'down on his knees')
c=cv2.VideoCapture('video/s6end/S6-6-r1.mp4'); c.set(1,269); put('06',c.read()[1],'last frame of the film')
