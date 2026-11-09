import cv2, numpy as np
def runs(idx):
    out=[]; 
    for i in idx:
        if out and i<=out[-1][1]+3: out[-1][1]=i
        else: out.append([i,i])
    return [(int(a),int(b)) for a,b in out]
def prof(path, box, name, th=0.5):
    im=cv2.imread(path); x0,y0,x1,y1=box; c=im[y0:y1,x0:x1]
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(float)
    wood=((hsv[...,0]>=4)&(hsv[...,0]<=22)&(hsv[...,1]>110)&(hsv[...,2]>70)&(hsv[...,2]<240)).astype(float)
    cv2.imwrite('build/fix-ending/wood_%s.png'%name,(wood*255).astype(np.uint8))
    print(name,'cols',runs(x0+np.where(wood.mean(0)>th)[0]))
    print(name,'rows',runs(y0+np.where(wood.mean(1)>th)[0]))
prof('build/up-s78/S9-window.png',(200,900,1680,2300),'win')
prof('build/up-s78/S9-house.png',(560,1560,1120,2080),'house')
