from guides2 import *
import json,jobs3 as j
g=zone(CL,T,poly([(503,1005),(528,1000),(566,1040),(566,1112),(478,1112),(478,1040),(490,1035)]),.8); S('in/s30b-guide.png',up(bat.lay(g,bat.at(*POSE['s30'])),(0,731,941,1672)))
p=[x for x in j.J if x['id']=='b5-s30a'][0]['prompt']
a="His RIGHT arm is the far one: the hand is still under the blade near the handle, the palm against its underside, the fingertips curling round the near edge; its forearm comes from the sleeve in the middle of the picture, behind the bat."
assert a in p
p=p.replace(a,"His RIGHT arm is the far one: its sleeve with the mustard trim is already in image 1 and stays exactly there. The hand carries the blade from below CLOSE TO THE HANDLE: it lies on the lower long edge of the blade only about one hand's width from the corner where the blade ends and the handle begins, just to the left of and below his other fist. The palm is under that edge, the four fingertips curl up round it onto the front of the blade. The elbow hangs low below the sleeve, the forearm goes up from it to the hand.")
J=[dict(id='b5-s30'+n,out=j.R+f'out/s30{n}.png',aspect='1:1',refs=[j.R+'in/s30b-guide.png',j.R+'in/standd-full.png',j.R+'in/take2-full.png'],prompt=p) for n in 'bc']
json.dump(dict(jobs=J),open('jobs-4.json','w'),indent=1)
