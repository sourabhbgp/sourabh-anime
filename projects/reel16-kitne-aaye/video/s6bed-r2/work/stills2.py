"""stills2.py: the bat blade and the quilt's fold (fold.py), one patch, the same pixels on every r1 still and in-between > work/fixed, work/mid; then 13 (breath) and sa, sb. 'put' = into Studio's slots."""
import sys,os,glob,json,hashlib,shutil; sys.path.insert(0,'video/s6bed-r2/work'); IN='video/s6bed/work/'; OUT='video/s6bed-r2/work/'; BD='board/frames/'
sha=lambda p:hashlib.sha1(open(p,'rb').read()).hexdigest()
if 'put' not in sys.argv:
    import cv2,numpy as np; sys.argv=['x']; ns={'__name__':'fold'}; exec(open(OUT+'fold.py').read(),ns); o,A=ns['o'],ns['A']
    m=np.abs(o.astype(int)-A).max(2)>0; ys,xs=np.where(m); print('patch x',xs.min(),xs.max(),'y',ys.min(),ys.max(),'%.2f %%'%(100*m.mean()))
    for sub in ('fixed','mid'):
        os.makedirs(OUT+sub,exist_ok=True)
        for f in sorted(glob.glob(IN+sub+'/*.png')):
            if f.endswith('S6-1-13.png'): continue
            i=cv2.imread(f); d=np.abs(i[m].astype(int)-A[m]).max(); assert d<=1,(f,d); i[m]=o[m]; cv2.imwrite(OUT+sub+'/'+os.path.basename(f),i)
    import breath2 as B,mids2; a=cv2.imread(OUT+'fixed/S6-1-02.png'); cv2.imwrite(OUT+'fixed/S6-1-13.png',B.lift(a,1,B.prep(a))); mids2.make(cv2.imread(OUT+'fixed/S6-1-03.png')); print(len(glob.glob(OUT+'fixed/*.png')),len(glob.glob(OUT+'mid/*.png')))
else:
    for f in sorted(glob.glob(OUT+'fixed/*.png')):
        s=os.path.basename(f)[:-4]; assert sha(f'{BD}{s}.png') in (sha(f'{IN}fixed/{s}.png'),sha(f)),'someone changed '+s
        j=json.load(open(f'{BD}{s}.json')) if os.path.exists(f'{BD}{s}.json') else {}; j.update(by='r16-s6bed-r2',note='The bat reads as a cricket bat: its wooden blade lies on the quilt, the end under a fold. Nothing else changed.',source='code on the still before; blade from S5-3-01')
        t=f'{BD}.{s}.json.tmp'; json.dump(j,open(t,'w')); os.replace(t,f'{BD}{s}.json'); t=f'{BD}.{s}.tmp.png'; shutil.copyfile(f,t); os.replace(t,f'{BD}{s}.png')
    print('put')
