#!/usr/bin/env python3
"""S1-22 (P2, night 4, 2.0 s): his cold plate, nobody. The S1-15 cold state as one flat picture, push 1.00 to 1.05, dust in the bulb light. No steam.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-22.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
SAFE=1.012   # keeps the picture edge outside the frame at zoom 1.00

build(HERE,'s122',{'fps':24,'dur':2.0,'iw':3344,'ih':1882,'plate':'assets/plate.jpg',
 'cam':{'z':[1.00*SAFE,1.05*SAFE],'cx':[0.5,0.5],'cy':[0.5,0.5]},
 'dust':[1500,500,3200,1500,7,0.34]})
