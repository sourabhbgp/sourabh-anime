import sys,json; sys.path.insert(0,'projects/thoda-waqt-hi/board/work/s1/v2')
from split import *
C=V+'cells/'
SPOT=("HIS SPOT IS LOCKED: he stands ONE STEP (about 60 cm) in front of his open arched gate, centred on the gate opening, on the wet road just past the kerb line; the open gate leaf is directly behind him with its arch top level with his head; the left gate pillar is behind his right shoulder (picture left of him); the porch lamp is above and behind him over the gate. Gate bars right behind him, never metres away, never beside him. ")
NOGATE={'S1-04ea','S1-04en','S1-07i1','S1-08da','S1-08db','S1-08dc','S1-03ha','S1-03hb','S1-05pa','S1-05pb','S1-05pc'}
CLOSE={'S1-02a','S1-02b','S1-02c','S1-03c','S1-03d','S1-04sa','S1-04sb','S1-04sc','S1-06a','S1-06b','S1-08b'}
CLOSEBG=("BACKGROUND OF THIS CLOSE SHOT: the camera looks from her side toward his house, so DIRECTLY behind his head and shoulders is HIS gate: the black arched gate bars and the left pillar close behind him, soft and slightly out of focus, the warm porch lamp glowing above and behind him. NOT the lane, NOT a far gate, NOT the house far away down the road. ")
HANDS2=("HER ARMS, seen from BEHIND: her RIGHT arm is on the picture RIGHT, that hand holds the umbrella shaft. Her LEFT arm is on the picture LEFT side of her back, hanging down, the hand hidden in her front LEFT jacket pocket. NO arm, hand or wrist crosses her back; never two arms on the same side; no watch. ")
SES={'P1':'01a1e115-f9d8-7952-9d9d-a4b514d544c7','P2':'01a1e10e-c465-7dd3-bae7-1ef54e4a058b','P3':'01a1e10c-c484-7b53-a892-a60ae028ea56',
     'P4':'01a1e11a-024b-79a3-8ae8-a5d7c54ec6f4','P5':'01a1e11c-f355-7643-aa87-231b349fa1fa'}
R={'gate':GATE,'street':STREET,'wet':WET,'girl':GIRL,'face':FACE,'tq':(L+'faces/03.png','his face in three-quarter view (face model only)'),
   'bow':(L+'faces/05.png','his head bowed down'),'body':(L+'body.png','his approved build')}
HERS={'S1-00w','S1-01','S1-01f','S1-02a','S1-02b','S1-02c','S1-03ha','S1-03hb','S1-03fb','S1-04sa','S1-04sb','S1-04sc','S1-05ta','S1-05tb','S1-05jb','S1-05pa','S1-05pb'}
TEARS5="TEARS: the first and only tear is the single warm drop described in this frame; nothing else from his eyes. "
CRY="TEARS: he cries quietly now: small tear drops falling from under the wet hair among the rain drips. Never streams. "
def tearline(fid):
    if fid in ('S1-08da','S1-08db','S1-08dc'): return TEARS5
    if fid=='S1-08b': return CRY
    return NOTEAR
GUARD="ONE tall vertical 9:16 film frame, full quality. Nothing important in the bottom 20 percent. No text, no captions, no signs, no symbols. Five fingers on every visible hand. "
def base(fid,sec,keys,pre=None,extra='',resume=True,first=None):
    refs=[]
    if first: refs.append(first)
    refs.append((C+fid+'.png','the approved storyboard cell for THIS frame: copy its composition, camera, poses and staging exactly, and draw it at full quality'))
    refs+= [R[k] for k in keys]
    assert len(refs)<=5,fid
    reftxt='; '.join(f'Image {i+1} is {d}' for i,(p,d) in enumerate(refs))+'. '
    her=fid in HERS
    pr=(reftxt+GUARD+STYLE+PLACE+HIM+tearline(fid)+(HER+HANDS2 if her else '')+WIND+FACECHK+('' if fid in NOGATE else SPOT)+(CLOSEBG if fid in CLOSE else '')+extra+"THE FRAME, "+fid+": "+(pre+' ' if pre else '')+clean(NOTE[fid]))
    pr=fix(pr)
    j={'id':fid,'out':F+fid+'.png','refs':[p for p,d in refs],'prompt':pr,'note':f'Scene 1 v2 full size, from SEQ2-{sec} cell.'}
    if resume: j['resume']=SES[sec]
    return j
def edit(fid,sec,session=None):
    pr=("Edit the last picture of this chat. Keep EVERYTHING identical: the same framing, camera, place, light, his body, hair, clothes and position"+(", and her" if fid in HERS else "")+"; change ONLY what is described here. "
        +clean(NOTE[fid])+" "+tearline(fid)+"Her face never visible. No falling rain lines. No text.")
    pr=fix(pr)
    return {'id':fid,'out':F+fid+'.png','resume':session or SES[sec],'edit_last':1,'prompt':pr,'note':f'Scene 1 v2 full size: edit of the previous frame of this cut.'}
STAGE=(F+'S1-01.png','the approved first frame of this scene: the STAGING reference: his exact spot right in front of his open arched gate, the gate, wall, pillar, porch lamp and house; keep him on exactly this spot relative to the gate')
def base2(fid,keys,first=None,pre=None,cell=False):
    refs=([first] if first else [])+([(C+fid+'.png','the storyboard cell for this frame (composition of the figure only)')] if cell else [])+[R[k] if isinstance(k,str) else k for k in keys]
    assert len(refs)<=5,fid
    reftxt='; '.join(f'Image {i+1} is {d}' for i,(p,d) in enumerate(refs))+'. '
    her=fid in HERS
    pr=(reftxt+GUARD+STYLE+PLACE+HIM+tearline(fid)+(HER+HANDS2 if her else '')+WIND+FACECHK+('' if fid in NOGATE else SPOT)+(CLOSEBG if fid in CLOSE else '')+"THE FRAME, "+fid+": "+(pre+' ' if pre else '')+clean(NOTE[fid]))
    return {'id':fid,'out':F+fid+'.png','refs':[p for p,d in refs],'prompt':fix(pr),'note':f'Scene 1 v2 full size (fresh job, staging locked to S1-01).'}
def fedit(fid,basefile,text=None,extra_refs=()):
    refs=[(F+basefile+'.png','the frame to EDIT')]+list(extra_refs)
    reftxt='; '.join(f'Image {i+1} is {d}' for i,(p,d) in enumerate(refs))+'. '
    pr=(reftxt+"Edit image 1. Keep EVERYTHING identical: the same framing, camera, place, light, his body, hair, clothes and his exact spot in front of his gate"+(", and her" if fid in HERS else "")+"; change ONLY what is described here. "
        +(text or clean(NOTE[fid]))+" "+tearline(fid)+"His RIGHT eye gold on picture LEFT, brown on the right. Brows never lowered or angry. Her face never visible. No falling rain lines. No text. Same 9:16 frame.")
    return {'id':fid,'out':F+fid+'.png','refs':[p for p,d in refs],'prompt':fix(pr),'note':f'Scene 1 v2 full size: edit of {basefile}.'}
ACROSS=(F+'S0-across.png','the approved view ACROSS the lane from his gate (the OTHER side of the lane): the background of this frame')
DOWN=(F+'S0-downlane.png','the approved view DOWN the lane from his gate, to the right: the background of this frame')
REV_ACROSS=("REVERSE SHOT: the camera stands at his gate looking AWAY from his house, toward her. Behind HER is the OTHER side of the lane exactly as in image 1: the tiled-roof house, the wall with the little gate, the empty plot with the wire fence and the broken brick wall, the leaning pole with the transformer and its streetlight, the covered scooter. His house, his gate and his porch are NOT in this picture (they are behind the camera); their warm light only falls from behind the camera as a warm rim on his hand and her jacket. ")
REV_DOWN=("REVERSE SHOT: the camera stands at his gate looking DOWN the lane to the right, exactly as in image 1: walls and gates on the left, the leaning pole with cables and the half-built house on the right, far streetlights. His house and gate are NOT in this picture (behind the camera); the porch light only falls as a warm rim on his hand and a streak on the road. ")
LOCK=("LIGHT AND SET LOCK: ONE warm light only: the porch lamp on the wall ABOVE THE FRONT DOOR of his house, behind the gate, exactly as in the gate view (door on the left with the lamp above it, the lit window to the RIGHT of the door, the small black arched gate in front). No lamp on a gate pillar, no other wall lamps. He is one step in front of his gate with his back to the house, facing the lane: the lamp is BEHIND him and a little to his right-hand side, so a warm rim lights the back of his head, his shoulders and the edges of his arms, while his front and face are cool blue from the open lane. The wet ground in front of him shows the lamp's warm streak reflection running from the gate toward the camera. The gate bars and pillar are right behind him (one step), never a house far away down the lane. ")
SETGATE=(F+'S0-gate.png','the approved gate view: THE set (copy this house, door, lamp above the door, window and arched gate exactly)')
def lockjob(fid,refs,camtext,extra=''):
    reftxt='; '.join(f'Image {i+1} is {d}' for i,(p,d) in enumerate(refs))+'. '
    pr=(reftxt+GUARD+STYLE+PLACE+HIM+tearline(fid)+LOCK+"IN THIS CAMERA: "+camtext+" "+extra+"THE FRAME, "+fid+": "+clean(NOTE[fid]))
    return {'id':fid,'out':F+fid+'.png','refs':[p for p,d in refs],'prompt':fix(pr),'note':'Scene 1 last part, redone on ONE set and light (LIGHT AND SET LOCK).'}
