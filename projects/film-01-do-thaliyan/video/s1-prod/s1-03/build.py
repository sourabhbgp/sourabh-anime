#!/usr/bin/env python3
"""S1-03 (TOP, night 1, 4.0 s), fix round 1: both plates go down, hers first, then his. TOP-N as ONE flat picture, locked framing with a
slow 2 degree whole-picture turn (base zoom 1.035 so the turned picture covers the frame).
ONE base drawing of her kneeling on her mat; per pose one layer = that body + the arms of the pose + the plate(s) she holds
(plate sprites at ONE size), with its shadow as a multiply map over the master. A plate that has been set is a fixed disc under her.
His plate is held at her knee, over her mat, until both hands carry it. Steam (short, over each plate, ending below the lota) starts as each plate lands.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-03.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
B=json.load(open(os.path.join(HERE,'../../../prod/cuts/G1/r2/work/boxes.json'))); AB,PA,PB=B['AB'],B['PA'],B['PB']
P=['K1','a1','a2','c','K2','d1','d2','K3','e1','K4']; SET_A,SET_B=20,69
build(HERE,'s103',{'fps':24,'dur':4.0,'iw':3344,'ih':1882,'plate':'assets/plate.jpg',
 'cam':{'z':[1.035,1.035],'rot':[-1.0,1.0],'cx':[0.5,0.5],'cy':[0.5,0.5]},
 'tracks':[{'name':'plateA','box':PA,'imgs':{'pa':'assets/pa.png'},'sched':[[0,None],[SET_A,'pa']]},
           {'name':'plateB','box':PB,'imgs':{'pb':'assets/pb.png'},'sched':[[0,None],[SET_B,'pb']]},
           {'name':'amma','box':[AB[0],AB[1],AB[2]-AB[0],AB[3]-AB[1]],'imgs':{k:{'src':'assets/amma-%s.png'%k,'sh':'assets/sh-%s.png'%k} for k in P},
            'sched':[[0,'K1'],[8,'a1'],[14,'a2'],[SET_A,'c'],[30,'K2'],[42,'d1'],[49,'d2'],[55,'K3'],[62,'e1'],[SET_B,'K4']]}],
 'steam':[{'x':1890,'y':770,'ph':0.0,'w':230,'h':250,'keys':[[0,0],[SET_A/24,0],[SET_A/24+0.5,0.5]]},
          {'x':1350,'y':1040,'ph':1.9,'w':230,'h':250,'keys':[[0,0],[SET_B/24,0],[SET_B/24+0.5,0.5]]}],
 'glow':[2750,380,950,0.045],'mshadow':[300,500,1100,820,0.15,0.7,0.12]})
