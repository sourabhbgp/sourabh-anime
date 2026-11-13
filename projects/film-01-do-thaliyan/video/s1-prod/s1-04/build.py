#!/usr/bin/env python3
"""S1-04 (P2, night 1, 3.5 s), fix round 1: she turns his plate to his seat and straightens his lota. P2-N as ONE flat picture, push 1.00 to
1.08 (no post parallax: the post stands behind the plate on the same floor). Hands = drawn states, cut to the hands' outline; their
shadows are multiply maps over the master. K1 0.67 s; the quarter turn through A, B, C to K2; then the upper hand goes to the lota
(L0u, L1u: fingertip on the lip) and then leaves as ONE drawn layer (L2u) sliding out to the right edge, as the lower hand
(L0lo) did before it; then the plate alone, steaming, 0.75 s.
Run: python3 build.py ; npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output ../../../render/cuts/S1-04.mp4 ."""
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"../_g1")); from g1comp import build
AB=json.load(open(os.path.join(HERE,'../../../prod/cuts/S1-04/work/boxes.json')))['AB']; SAFE=1.012
box=[AB[0],AB[1],AB[2]-AB[0],AB[3]-AB[1]]; im=lambda k:{'src':'assets/h-%s.png'%k,'sh':'assets/s-%s.png'%k}
build(HERE,'s104',{'fps':24,'dur':3.5,'iw':3344,'ih':1882,'plate':'assets/plate.jpg',
 'cam':{'z':[1.00*SAFE,1.08*SAFE],'cx':[0.5,0.515],'cy':[0.5,0.53]},
 'tracks':[{'name':'hands','box':box,'imgs':{k:im(k) for k in ('K1','A','B','C','K2','L0u','L1u')},
            'sched':[[0,'K1'],[16,'A'],[22,'B'],[28,'C'],[34,'K2'],[48,'L0u'],[52,'L1u'],[58,None]]},
           # fix round 2 (R2): the upper hand leaves the same way: L2's hand, one drawn layer, travels right until it is out of the picture
           {'name':'upper','box':box,'imgs':{'L2u':im('L2u')},'sched':[[0,None],[58,'L2u'],[66,None]],
            'slide':[[58,0],[59,30],[60,110],[61,230],[62,370],[63,510],[64,640],[65,760]]},
           # the lower hand leaving: one drawing, the whole layer travelling right until it is out of the picture (2x px by frame)
           {'name':'lower','box':box,'imgs':{'L0lo':im('L0lo')},'sched':[[0,None],[48,'L0lo'],[61,None]],
            'slide':[[48,-50],[49,-10],[50,70],[52,200],[54,370],[56,540],[58,680],[60,780]]}],
 'steam':[{'x':1790,'y':1330,'ph':0.0,'w':330,'h':820,'keys':[[0,0.46]]},{'x':1960,'y':1300,'ph':1.4,'w':360,'h':900,'keys':[[0,0.5]]},{'x':2120,'y':1340,'ph':2.7,'w':320,'h':780,'keys':[[0,0.44]]}],
 'mshadow':[2500,300,3000,700,0.3,0.6,0.11],'dust':[1500,500,3200,1500,6,0.32]})
