# needles apart: the hands cell of each shot pasted back over its base
from lib4 import *
C=[('S4-1','B1',540,1330,330),('S4-2','layers/S42-base',470,980,330),('S4-3','B3',611,700,330),('S4-4','B4',540,1190,400),('S4-5','B5',420,820,360)]
IN=dict(zip([c[0] for c in C],range(5)))
def apart(sh):
    s,n,x,y,w=C[IN[sh]]; B=L(n); S=L('hands-out'); i=IN[sh]; k=S.shape[1]/1536; cell=S[int(((i//3)*512+4)*k):int(((i//3)*512+508)*k),int(((i%3)*512+4)*k):int(((i%3)*512+508)*k)]
    cell=cv2.resize(cell,(w,w),interpolation=cv2.INTER_AREA); e=B.copy(); e[y:y+w,x:x+w]=cell; b=B[y:y+w,x:x+w]
    c2,wr=align(b,cell,[[.2,.12,.98,.62]] if sh!='S4-3' else [[.45,.05,1,1]]); print(sh,'shift',wr[:,2].round(2)); e[y:y+w,x:x+w]=lowmatch(b,c2,[(0,0,1,1)],s=40); return B,e,(x,y,w)
MASK={'S4-1':[(552,1345),(941,1345),(941,1500),(700,1560),(585,1560),(548,1480)],'S4-3':[(748,800),(768,720),(838,720),(862,775),(941,775),(941,1040),(860,1030),(700,1000),(735,900)],
 'S4-4':[(560,1215),(930,1215),(930,1400),(890,1430),(600,1430),(560,1400)],'S4-5':[(430,840),(770,840),(770,985),(720,1010),(480,1010),(430,985)],'S4-2':[(485,1010),(800,1010),(800,1106),(778,1112),(778,1180),(603,1180),(603,1134),(540,1130),(485,1106)]}
if __name__=='__main__':
    r=[]
    for sh in IN:
        B,e,(x,y,w)=apart(sh); m=np.zeros(B.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(MASK[sh],np.int32)],1); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)
        cv2.imwrite(D+f'layers/{sh.replace("-","")}-hands-apart.png',np.dstack([np.clip(e,0,255)[...,::-1],m*255]).astype(np.uint8)); o=paste(B,e,m); save(o,D+'out/'+sh+'-knit2.png'); f=lambda a:cv2.resize(a[y:y+w,max(0,x):x+w],(500,500)); r.append(cv2.vconcat([f(B),f(o)]))
    cv2.imwrite(SP+'h.png',np.clip(cv2.hconcat(r),0,255).astype(np.uint8)[...,::-1])
