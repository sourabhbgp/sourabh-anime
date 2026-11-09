"""Measure the glass edges of the S9-window and S9-house windows (2x plates, build/up-s78) -> build/fix-ending/grid.json.
Each edge: median over many scan lines of where the wood mask (orange-brown frame) ends, with a sub-pixel 0.5 crossing."""
import cv2, numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..')
from grid_probe2 import woodmask
def edge(m, axis, pos, lines, side, w=14):
    """axis 'x': vertical edge near x=pos, scanning rows `lines`; side=+1 if wood is on the left (edge = end of wood going right), -1 if wood on the right."""
    res=[]
    for l in lines:
        p = m[l-1:l+2, pos-w:pos+w+1].mean(0) if axis=='x' else m[pos-w:pos+w+1, l-1:l+2].mean(1)
        p = np.convolve(p, [.25,.5,.25], 'same')
        idx = range(1, len(p)-1)
        if side>0: cand=[i for i in idx if p[i]>=.5 and p[i+1]<.5]
        else: cand=[i for i in idx if p[i]<.5 and p[i+1]>=.5]
        if not cand: continue
        i=min(cand, key=lambda i: abs(i-w)); f=i+(p[i]-.5)/(p[i]-p[i+1]+1e-9)
        res.append(pos-w+f+0.5)   # boundary in pixel-edge coordinates
    res=np.array(res); med=float(np.median(res)); good=np.abs(res-med)<1.5
    return round(med,2), int(good.sum()), len(lines)
def run(path, E):
    m=woodmask(cv2.imread(path)); out={}
    for k,(axis,pos,lines,side) in E.items():
        out[k]=edge(m,axis,pos,lines,side); print(' ',k,out[k])
    return {k:v[0] for k,v in out.items()}
rW=lambda a,b: list(range(a,b,4))
print('S9-window')
EW={'L':('x',328,rW(1010,1355)+rW(1390,1720),+1), 'm1a':('x',613,rW(1010,1355),-1), 'm1b':('x',632,rW(1010,1355),+1),
    'ca':('x',921,rW(1010,1355)+rW(1390,1720),-1), 'cb':('x',961,rW(1010,1355)+rW(1390,1720),+1), 'R':('x',1542,rW(1010,1355)+rW(1390,1720),-1),
    'Ttop_L':('y',1001,rW(340,600)+rW(640,910),+1), 'Ttop_R':('y',995,rW(970,1530),+1),
    'r1a_L':('y',1362,rW(340,600)+rW(640,910),-1),'r1b_L':('y',1381,rW(340,600)+rW(640,910),+1),
    'r1a_R':('y',1363,rW(970,1530),-1),'r1b_R':('y',1381,rW(970,1530),+1),
    'r2a_L':('y',1726,rW(340,600)+rW(640,910),-1),'r2b_L':('y',1743,rW(340,600)+rW(640,910),+1),
    'r2a_R':('y',1726,rW(970,1530),-1),'r2b_R':('y',1741,rW(970,1530),+1),
    'B_L':('y',2181,rW(340,600)+rW(640,910),-1),'B_R':('y',2181,rW(970,1530),-1)}
gw=run('build/up-s78/S9-window.png',EW)
rH=lambda a,b: list(range(a,b,2))
print('S9-house')
EH={'L':('x',622,rH(1625,1730)+rH(1750,1855),+1),'m1a':('x',721,rH(1625,1730)+rH(1750,1855),-1),'m1b':('x',729,rH(1625,1730)+rH(1750,1855),+1),
    'ca':('x',827,rH(1625,1730)+rH(1750,1855)+rH(1875,2005),-1),'cb':('x',842,rH(1625,1730)+rH(1750,1855)+rH(1875,2005),+1),'R':('x',1040,rH(1625,1730)+rH(1750,1855)+rH(1875,2005),-1),
    'Ttop_L':('y',1617,rH(630,715)+rH(735,820),+1),'Ttop_R':('y',1617,rH(850,1035),+1),
    'r1a_L':('y',1736,rH(630,715)+rH(735,820),-1),'r1b_L':('y',1745,rH(630,715)+rH(735,820),+1),
    'r1a_R':('y',1736,rH(850,1035),-1),'r1b_R':('y',1745,rH(850,1035),+1),
    'r2a_L':('y',1860,rH(630,715)+rH(735,820),-1),'r2b_L':('y',1868,rH(630,715)+rH(735,820),+1),
    'r2a_R':('y',1860,rH(850,1035),-1),'r2b_R':('y',1868,rH(850,1035),+1),
    'B_L':('y',2015,rH(630,715)+rH(735,820),-1),'B_R':('y',2016,rH(850,1035),-1)}
gh=run('build/up-s78/S9-house.png',EH)
json.dump({'S9-window_2x':gw,'S9-house_2x':gh,'note':'glass edges in 2x-plate pixel-edge coords (x: L, mullion m1a/m1b, centre stile ca/cb, R; y per sash: top, rail1 a/b, rail2 a/b, bottom)'},open('build/fix-ending/grid.json','w'),indent=1)
