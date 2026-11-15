import sys,re,json; sys.path.insert(0,'projects/thoda-waqt-hi/board/work/s1/v2')
from gen import *
ARM_OLD="her free LEFT hand is in her jacket pocket (just the bent elbow shows)"
ARM_NEW="her LEFT arm hangs down along her LEFT side, on the picture-LEFT edge of her back, the forearm going forward out of our sight because that hand is in her front jacket pocket (we do NOT see that hand); NO arm or hand crosses her back"
def fix(pr):
    pr=pr.replace(ARM_OLD,ARM_NEW)
    m=re.search(r'Around her boots the wet road is calm:.*?rim sheds its water\.',pr)
    if m: pr=pr.replace(m.group(0),'Around her boots '+DRY)
    pr=pr.replace('planted at the edge of her dry circle, in the line of splashes','planted at the edge of the less wet patch near her boots')
    pr=pr.replace('her dry circle','the less wet patch under her umbrella').replace('dry circle','less wet patch')
    return pr
LAY={2:('1:1','2 tall panels side by side'),3:('16:9','3 tall panels side by side in one row'),4:('9:16','4 tall panels in a grid of 2 across and 2 rows')}
GIRL=(F+'S0-girl-back.png','her approved sheet from behind')
WET=(F+'S0-lead-wet.png','his approved soaked character sheet'); FACE=(L+'master-face.png','THE face of the young man (copy it exactly)')
GATE=(F+'S0-gate.png','the approved gate view of his house at night'); STREET=(F+'S0-street.png','the approved master of the whole lane')
FACECHK="Water on his face: only small round drops on the forehead, hair tips and chin; the cheeks below the eyes are CLEAR, no line of water starts at an eye. Smooth young hands, no veins. "
def job(sec,refs,direction,frames,extra='',her=True,tears=NOTEAR):
    a,l=LAY[len(frames)]
    j=build(sec,a,l,refs,direction,frames,WIND+(HANDS if her else '')+FACECHK+extra,her=her,tears=tears)
    j['prompt']=fix(j['prompt']); j['note']=f'Scene 1 v2 section {sec} (split for bigger cells).'
    return j
