"""Shared: r5's tools (cwd becomes r5's folder), N = this folder"""
import os,sys; N=os.path.dirname(os.path.abspath(__file__))+'/'; R5=N.replace('s1r6','s1r5'); os.chdir(R5); sys.path.insert(0,R5); sys.path.insert(0,N)
from final import *; import json
from jobs1 import END
Q='projects/reel16-kitne-aaye/video/s1r6/workB/'; Q5=Q.replace('s1r6','s1r5'); F=lambda n:rd(f'{R5}out/F-{n}.png')
def crop(i,b,n=1254): return cv2.resize(i[b[1]:b[3],b[0]:b[2]],(n,n*(b[3]-b[1])//(b[2]-b[0])),interpolation=cv2.INTER_CUBIC)
def jobs(name,L): json.dump(dict(jobs=[dict(id='b6-'+i,out=Q+f'out/{i}.png',aspect=a,refs=r,prompt=p) for i,a,r,p in L]),open(N+f'jobs-{name}.json','w'),indent=1); print(len(L),'jobs',name)
