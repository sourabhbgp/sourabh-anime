"""stills.py : the 15 stills with him, fixed (A1, B3, B7, B8) > work/fixed/<slot>.png; with 'put' they go to board/frames (tmp + rename)."""
import sys,os,json,hashlib,shutil; sys.path.insert(0,'video/s6bed/work'); import cv2, numpy as np, knob, breath
from faces import papa_up,papa_mouth,mummy_look
O='video/s6bed/work/old/'; N='video/s6bed/work/fixed/'; B='board/frames/'
FX={'02':[],'03':[],'09a':[],'09b':[],'11a':[],'11b':[],'04':[papa_mouth],'05':[papa_up,papa_mouth],'06':[papa_up,mummy_look],'12':[papa_up,papa_mouth,mummy_look],'07':[papa_mouth,mummy_look],'08':[papa_mouth,mummy_look],'10a':[mummy_look],'10b':[mummy_look]}
SAY={'k':'knob off her neck, down against her LEFT fist','p':'his lids lower','m':'level mouth line darker','u':'her lids a little lower, corners up a hair','b':'her breath three times larger'}
def tag(n): return [SAY['k']]+[SAY[{'papa_up':'p','papa_mouth':'m','mummy_look':'u'}[f.__name__]] for f in FX.get(n,[])]+([SAY['b']] if n=='13' else [])
sha=lambda p:hashlib.sha1(open(p,'rb').read()).hexdigest()
if 'put' not in sys.argv:
    os.makedirs(N,exist_ok=True)
    for n,F in FX.items():
        a=knob.fix(cv2.imread(f'{O}S6-1-{n}.png')); [f(a) for f in F]; cv2.imwrite(f'{N}S6-1-{n}.png',a)
        if n=='02': cv2.imwrite(N+'S6-1-13.png',breath.lift(a,1,breath.prep(a)))
    b=cv2.imread(N+'S6-1-02.png').astype(int)
    for n in list(FX)+['13']:
        a=cv2.imread(f'{N}S6-1-{n}.png').astype(int); o=cv2.imread(f'{O}S6-1-{n}.png').astype(int); d=np.abs(a-o).max(2)>6; ys,xs=np.where(d); q=np.abs(a-b).max(2)[1890:2080,1160:1320].max(); print(n,a.shape,'changed %.2f %%'%(100*d.mean()),'x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'| knob patch against 02:',q)
else:
    for n in list(FX)+['13']:
        s=f'S6-1-{n}'; assert sha(f'{B}{s}.png') in (sha(f'{O}{s}.png'),sha(f'{N}{s}.png')),'someone changed '+s
        j=json.load(open(f'{B}{s}.json')) if os.path.exists(f'{B}{s}.json') else {}; j.update(by='r16-s6bed',note='Fixed after the continuity check: '+'; '.join(tag(n))+'.',source='code on the still before'); t=f'{B}.{s}.json.tmp'; json.dump(j,open(t,'w')); os.replace(t,f'{B}{s}.json')
        t=f'{B}.{s}.tmp.png'; shutil.copyfile(f'{N}{s}.png',t); os.replace(t,f'{B}{s}.png')
    print('put',len(FX)+1)
