#!/usr/bin/env python3
"""S1-14 (SIDE, night 2, 2.5 s): the S1-06 pilot picture, flat, with a slow PULL (pilot note). Amma = the pilot's KEY-B drawing
(head bowed, hands in lap), breath only. One thin steam thread per plate, NO moths (time has passed). The 12 f dissolve in is the assembly's.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-14.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
SAFE=1.012   # keeps the picture edge outside the frame at zoom 1.00

B=json.load(open(os.path.join(HERE,'../../../prod/cuts/S1-14/work/boxes.json'))); AB=B['AB']
build(HERE,'s114',{'fps':24,'dur':2.5,'iw':B['W'],'ih':B['H'],'plate':'assets/plate.jpg',
 'cam':{'z':[1.05*SAFE,1.00*SAFE],'cx':[0.5,0.5],'cy':[0.5,0.5]},
 'tracks':[{'name':'amma','box':[AB[0],AB[1],AB[2]-AB[0],AB[3]-AB[1]],'imgs':{'b':'assets/amma-b.png'},'sched':[[0,'b']],'breath':{'from':0.0,'period':4.4,'amp':1.5}}],
 'steam':[{'x':1360,'y':1146,'ph':0.0,'w':120,'h':300,'keys':[[0,0.34]]},{'x':1652,'y':1258,'ph':1.9,'w':120,'h':300,'keys':[[0,0.30]]}],
 'glow':[2236,224,620,0.10],'dust':[1500,300,2700,1100,6,0.40]})
