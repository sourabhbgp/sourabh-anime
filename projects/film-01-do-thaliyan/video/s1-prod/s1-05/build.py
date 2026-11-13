#!/usr/bin/env python3
"""S1-05 (TOP, night 1, 2.5 s), fix round 1: the hook image. TOP-N with both hot plates, ONE flat picture, push 1.00 to 1.10 with a slow
2 degree whole-picture turn (base zoom 1.035). She is the SAME kneeling base drawing as S1-03, on her mat: her hands come back
from his plate (w1, w2, w3: arms only) and rest on her thighs (the base). Shadows are multiply maps over the master.
Steam on both plates is short and ends below the lota. Moth shadow over his mat.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-05.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
AB=json.load(open(os.path.join(HERE,'../../../prod/cuts/G1/r2/work/boxes.json')))['AB']
build(HERE,'s105',{'fps':24,'dur':2.5,'iw':3344,'ih':1882,'plate':'assets/plate.jpg',
 'cam':{'z':[1.035,1.135],'rot':[-1.0,1.0],'cx':[0.5,0.492],'cy':[0.5,0.478]},
 'tracks':[{'name':'amma','box':[AB[0],AB[1],AB[2]-AB[0],AB[3]-AB[1]],'imgs':{k:{'src':'assets/amma-%s.png'%k,'sh':'assets/sh-%s.png'%k} for k in ('w1','w2','w3','base')},
            'sched':[[0,'w1'],[5,'w2'],[10,'w3'],[14,'base']],'breath':{'from':0.7,'period':4.2,'amp':1.2}}],
 'steam':[{'x':1890,'y':770,'ph':0.0,'w':230,'h':250,'keys':[[0,0.5]]},{'x':1350,'y':1040,'ph':1.9,'w':230,'h':250,'keys':[[0,0.5]]}],
 'glow':[2750,380,950,0.045],'mshadow':[420,560,1250,930,0.2,0.7,0.13]})
