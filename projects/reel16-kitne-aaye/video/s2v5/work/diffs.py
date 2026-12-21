import numpy as np, cv2, sys
F='board/frames/'
def L(i): return cv2.imread(F+i+'.png').astype(np.int16)
def boxes(a,b,th=12):
    d=(np.abs(a-b).max(2)>th).astype(np.uint8)
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(d,np.ones((25,25),np.uint8)))
    out=[tuple(s) for s in st[1:] if s[4]>800]
    return int(d.sum()), sorted(out,key=lambda s:-s[4])[:6]
G={'S2-E1-master':['S2-E1-pick','S2-E1-bitemid','S2-E1-bite','S2-E1-chew','S2-E1-papa-talk','S2-E1-turnhalf-r1','S2-E1-turn-r1','S2-E1-badhiya-r1'],
 'S2-E2-base':['S2-E2-papa-talk','S2-E2-armlow-r1','S2-E2-armmid1-r1','S2-E2-armmid2-r1','S2-E2-thumb-r1','S2-E2-blink-r1'],
 'S2-E2-thumb-r1':['S2-E2-blink-r1'],
 'S2-E1-turn-r1':['S2-E1-badhiya-r1','S2-E1-turnhalf-r1'],
 'S2-E3-base-r1':['S2-E3-papa-chin-r1','S2-E3-papa-smile-r1','S2-E3-exit1-r1','S2-E3-exit2-r1','S2-H-thumb-up-r1'],
 'S2-H-thumb-up-r1':['S2-H-down1-r1','S2-H-down2-r1','S2-H-down3-r1','S2-H-down4-r1','S2-H-blink-r1','S2-H-eyes-plate-r1','S2-H-push1-r1','S2-H-push2-r1','S2-H-push3-r1'],
 'S2-H-down4-r1':['S2-H-blink-r1','S2-H-eyes-plate-r1'],
 'S2-H-eyes-plate-r1':['S2-H-push1-r1'],
}
for r,ls in G.items():
    a=L(r)
    for i in ls:
        n,b=boxes(a,L(i)); print(f'{r:18s} -> {i:20s} px={n:7d}', [(x,y,w,h) for x,y,w,h,_ in b])
