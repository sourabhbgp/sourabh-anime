from base import *
POSE.update(d6=pose(5,(573,978)),d16=pose(16,(562,991)),d46=pose(46,(526,1043)),d68=pose(68,(496,1083)))
for n,t in (('l1',.3),('l2',.72)): POSE[n]=(tuple(np.array(POSE['stand'][0])*(1-t)+np.array(POSE['lift'][0])*t),POSE['stand'][1]*(1-t)+POSE['lift'][1]*t)
