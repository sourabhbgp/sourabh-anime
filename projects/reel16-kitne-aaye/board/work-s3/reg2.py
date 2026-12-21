import s32; from s32 import *
P={'face':(560,540,760,720),'ear':(700,640,860,760),'lhand':(770,1220,940,1370),'cuff':(790,1100,941,1230),'collar':(560,800,760,920),'shirt':(600,1000,740,1250),'deskline':(560,1235,720,1285)}
def off(a,b,box):
    x0,y0,x1,y1=box; ga,gb=[cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32) for i in(a,b)]
    m=8; t=cv2.resize(gb[y0+m:y1-m,x0+m:x1-m],None,fx=4,fy=4,interpolation=3); s=cv2.resize(ga[y0:y1,x0:x1],None,fx=4,fy=4,interpolation=3)
    r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r); return round(l[0]/4-m,2),round(l[1]/4-m,2),round(v,3)
if __name__=='__main__':
    for n in('2-P4-t1','2-P5-t3','2-P6-t2','2-P7-t2'):
        E=load(n+'.png'); print(n,{k:off(K,E,b) for k,b in P.items()})
