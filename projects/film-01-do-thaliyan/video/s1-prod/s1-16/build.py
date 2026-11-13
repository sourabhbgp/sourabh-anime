#!/usr/bin/env python3
"""S1-16 (TOP, night 3, 2.5 s), fix round 1: both plates cold; she takes her own plate. TOP-N with his cold plate as ONE flat picture,
slow pull 1.10 to 1.00. Her cold plate is a fixed disc until she lifts it, then a plate sprite of the SAME size in her hands.
She is the same kneeling base drawing as S1-03 and S1-05: base 1.0 s, then arms only: w3, h1 (reach), g3 (grip), g4, g5 (lift,
a little toward her). Shadows are multiply maps. No steam, no moths.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-16.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
B=json.load(open(os.path.join(HERE,'../../../prod/cuts/G1/r2/work/boxes.json'))); AB,PA=B['AB'],B['PA']; SAFE=1.012; LIFT=42
build(HERE,'s116',{'fps':24,'dur':2.5,'iw':3344,'ih':1882,'plate':'assets/plate.jpg',
 'cam':{'z':[1.10*SAFE,1.00*SAFE],'cx':[0.5,0.5],'cy':[0.48,0.5]},
 'tracks':[{'name':'plateA','box':PA,'imgs':{'pa':'assets/pa.png'},'sched':[[0,'pa'],[LIFT,None]]},
           {'name':'amma','box':[AB[0],AB[1],AB[2]-AB[0],AB[3]-AB[1]],'imgs':{k:{'src':'assets/amma-%s.png'%k,'sh':'assets/sh-%s.png'%k} for k in ('base','w3','h1','g3','g4','g5')},
            'sched':[[0,'base'],[24,'w3'],[28,'h1'],[34,'g3'],[LIFT,'g4'],[48,'g5']],'breath':{'from':0.0,'period':4.2,'amp':1.0}}],
 'glow':[2750,380,950,0.04]})
