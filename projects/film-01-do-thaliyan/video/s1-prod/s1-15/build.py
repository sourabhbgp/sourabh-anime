#!/usr/bin/env python3
"""S1-15 (P2, night 2, 2.5 s): his plate goes cold. P2-N flat (the post stands behind the plate on the same floor: no parallax, pilot note),
creep 1.00 to 1.03. Thin steam 0.8 s, the cold food state melts in over 24 f through one fixed mask over the thali, the steam dies inside it, cold 0.7 s.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-15.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
SAFE=1.012   # keeps the picture edge outside the frame at zoom 1.00

x0,y0,x1,y1=[2*v for v in json.load(open(os.path.join(HERE,'../../../prod/cuts/S1-15/work/boxes.json')))['box']]
build(HERE,'s115',{'fps':24,'dur':2.5,'iw':3344,'ih':1882,'plate':'assets/plate.jpg',
 'cam':{'z':[1.00*SAFE,1.03*SAFE],'cx':[0.5,0.5],'cy':[0.5,0.5]},
 'fades':[{'src':'assets/cold.png','box':[x0,y0,x1-x0,y1-y0],'keys':[[19,0],[43,1]]}],
 'steam':[{'x':1900,'y':1330,'ph':0.0,'w':330,'h':820,'keys':[[0,0.36],[0.8,0.34],[1.45,0.0]]}],
 'dust':[1500,500,3200,1500,6,0.32]})
