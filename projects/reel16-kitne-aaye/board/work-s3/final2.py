import wide; from wide import *
from concurrent.futures import ThreadPoolExecutor
L=[('2-read','a_read'),('2-corner','b_corner'),('2-papa','c_papa'),('2-yawn1','d_yawn1'),('2-yawn2','e_yawn2'),('2-turn','f_turn'),('2-up','g_up'),('2-papa-small','h_papa_small'),('2-papa-aa','i_papa_aa'),
('2-bend','j_bend'),('2-ask-aa','k_agar'),('2-ask-oo','k2_oo'),('2-ask-small','k3_small'),('2-smile','l_smile'),('2-lift-talk','m_lift'),('2-lift-smile','m3_lift'),('2-shawl-talk','n_shawl'),('2-shawl-aa','n2_aa'),('2-shawl-oo','n3_oo'),('2-shawl-smile','n4_smile'),
('2-half','o_half'),('2-shut-down','p_shut'),('2-shut-up','q_up'),('2-tum-talk','r_talk'),('2-tum-oo','r3_oo'),('2-lips','s_lips'),('2-away','t_away')]
if __name__=='__main__':
    def one(t): v=widen(load(f'n/{t[1]}.png')); save(v,f'out/{t[0]}.png'); return cv2.resize(v,(287,510),interpolation=cv2.INTER_AREA),cv2.resize(v,(143,255),interpolation=cv2.INTER_AREA)
    with ThreadPoolExecutor(5) as ex: T=list(ex.map(one,L))
    s=np.zeros((3*516,9*292,3),np.float32)
    for i,(a,_) in enumerate(T): y,x=(i//9)*516,(i%9)*292; s[y:y+510,x:x+287]=a
    save(s,'/private/tmp/claude-501/s/456546152358/scratchpad/seq.png'); p=np.zeros((2*260,14*147,3),np.float32)
    for i,(_,a) in enumerate(T): y,x=(i//14)*260,(i%14)*147; p[y:y+255,x:x+143]=a
    save(p,'/private/tmp/claude-501/s/456546152358/scratchpad/phone.png')
    m=load('layers/2-papa-chair.png') if False else None
