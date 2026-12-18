from comp import *
P=rd('in/p465.png'); E=rd('in/p530.png'); T=rd('in/reg-take2b.png'); D=rd('in/reg-standd.png'); up=lambda i,b,n=1254:cv2.resize(i[b[1]:b[3],b[0]:b[2]],(n,n),interpolation=cv2.INTER_CUBIC)
def pose(deg,piv,grip=264):
    """bat turned deg from lying, the grip point (grip px from the handle's end) at piv"""
    a=np.deg2rad(bat.ANG0+deg); u=np.array([-np.cos(a),np.sin(a)]); return tuple(np.array(piv,float)-u*grip),deg
POSE=dict(take=(tuple(bat.TOP),0),s30=pose(30,(545,1012)),s62=pose(62,(508,1072)),stand=((550,830),90-13-bat.ANG0),lift=pose(90-7-bat.ANG0,(497,992)))
def clean():
    """the room, the girl and his shirt without bat and arms; what nobody has drawn stays a flat patch"""
    g=E.copy(); z=poly([(0,900),(560,900),(560,1140),(0,1140)]); g=zone(g,D,z,1.5)
    f=lambda p,c:cv2.fillPoly(g,[np.int32(p)],c,cv2.LINE_AA); ol,fl,navy=(72,104,118),(84,134,208),(62,28,22)
    f([(420,900),(505,900),(505,1130),(420,1130)],ol); f([(400,1130),(570,1130),(570,1260),(400,1260)],fl); f([(505,820),(860,900),(800,1062),(770,1280),(560,1270),(562,1120),(500,1030)],navy); return g
CL=clean()
if __name__=='__main__':
    S('in/clean-rough.png',CL); DB=(0,731,941,1672)
    for k in ('s30','s62','lift'): print(k,bat.at(*POSE[k])[2].round(),np.round(POSE[k][0])); S(f'in/{k}-guide.png',up(bat.lay(CL,bat.at(*POSE[k])),DB))
    S('in/take2-full.png',up(zone(P,T,poly([(145,745),(940,745),(940,1535),(145,1535)]),4),DB)); S('in/standd-full.png',up(D,DB))
