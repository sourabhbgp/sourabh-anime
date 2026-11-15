import json,re,sys
P='projects/thoda-waqt-hi/'; B=P+'board/'; F=B+'frames/'; L='brand/characters/lead/'; LO=P+'lead-options/frames/'; V=B+'work/s1/v2/'
k=json.load(open(B+'konte-S1-v2.json'))
NOTE={}
for c in k['cuts']:
    for p in c['panels']:
        fid=p['img'].split('/')[-1][:-4]
        NOTE.setdefault(fid,p.get('note',''))
def clean(t):
    t=re.sub(r'\s*\(FACES-S1 UPDATE 2:[^)]*\)','',t)
    t=re.sub(r'\s*\(FACES[- ]S1[^)]*\)','',t)
    t=re.sub(r'\(small, FACES-S1\)','(small)',t)
    t=re.sub(r'Build note:.*$','',t)
    t=t.replace('(as on S0-girl-back)','(as on her sheet)').replace('(from S0-street: ','(as in the lane master: ')
    t=t.replace('(S1-07t is an edit of this same drawing)','').replace('(S1-03fb is an edit of this drawing)','')
    t=t.replace(' (the only C11 drawing v2 needs)','').replace(' (this replaces v1 S1-04eb, which had the tear)','')
    return t.strip()
STYLE="STYLE: rich illustrated anime like the approved place and sheets: fine black ink outlines, soft painted shading, detailed but clean, characters drawn exactly like their sheets and lit by the scene light. "
PLACE=("PLACE: night, about 10 pm, outside his house near its gate in a Bengaluru residential lane, steady rain: everything soaked, wet sheen, puddles and rain rings on the road, but ABSOLUTELY NO falling rain is drawn: no rain lines, no streaks, no dashes or drops in the air in any panel (rain is added later as a video layer); rain shows ONLY as rings in puddles, splashes on the ground, drips from the umbrella rim and hair, and the wet sheen. His house is on the LEFT of the picture: off-white plastered house, brown front door under a small porch with a warm porch lamp over the door (the ONLY warm light), a lit window, an off-white compound wall with a small black ARCHED iron gate. The lane runs off to the RIGHT into deep blue night (a leaning pole with cables, neighbour walls, far cool streetlights). Sides never change: he is on the left, she is on the right, she leaves to the right. ")
HIM=("HIM: the young man of the sheets, 19 to 20, soaked: navy oversized ringer tee gone near black with the wet, darkened mustard-ochre collar and cuffs, wet black knee shorts, white flip-flops, no umbrella, hands empty, black hair rain-flattened and matted in wet strands, warm brown skin with a wet sheen, average build, no birthmark. His RIGHT eye is GOLD and is on the LEFT side of the picture; his LEFT eye is dark BROWN on the right side (never mirror him). "
"HIS FACE when it shows: quiet, mature heartbreak that he HOLDS IN: inner ends of the eyebrows raised and drawn together with a soft crease, eyes dark and glassy, lips pressed, chin pushed up, jaw tight. Never: a smile, angry lowered brows, squeezed-shut eyes, an open wailing mouth, sweat drops, comic marks. ")
NOTEAR="TEARS: NONE in any panel of this image. His skin is wet from RAIN only (small round drops and thin wet sheen); no drop on a lower lid, no line of water running from an eye, nothing that could read as a tear. "
HER=("HER: a young woman seen ONLY from behind or from the collar down: wavy dark shoulder-length hair, light blue denim jacket, cream floral midi skirt, brown ankle boots, an open NAVY umbrella with the shaft in her RIGHT hand held over HERSELF only. She is DRY, half turned to the lane (boots pointing to frame right), her free LEFT hand in her jacket pocket, no phone, she never looks back. Her face is NEVER visible: no cheek, no cheek edge, no profile, no nose, no chin, no ear. ")
TAIL=("Every panel is a tall vertical frame with a thin white gutter between panels, in the stated order. Each panel has its own camera exactly as described; inserts are their own close pictures, not crops of a wider panel; panels described as the same drawing keep identical framing, place and figure and change only what is named. No text, no numbers, no captions, no speech bubbles anywhere. Five fingers on every visible hand. ")
def build(sec,aspect,layout,refs,direction,frames,extra,her=True,tears=NOTEAR):
    reftxt='; '.join(f'Image {i+1} is {d}' for i,(p,d) in enumerate(refs))+'. '
    pan=[]
    for i,(fid,pre) in enumerate(frames):
        pan.append(f'({i+1}) {fid}: '+(pre+' ' if pre else '')+clean(NOTE[fid]))
    pr=(reftxt+f"A STORYBOARD SEQUENCE for one short section of a film scene: {layout}, read left to right, top row first. THE SECTION: "+direction+" "+STYLE+PLACE+HIM+tears+(HER if her else '')+extra+"THE PANELS: "+' '.join(pan)+' '+TAIL)
    return {'id':'SEQ2-'+sec,'aspect':aspect,'out':LO+f'SEQ2-{sec}.png','refs':[p for p,d in refs],'prompt':pr,'note':f'Scene 1 version 2, section {sec} sequence (konte-S1-v2).'}
def write(jobs,name):
    json.dump({'board':P+'lead-options','jobs':jobs},open(V+name,'w'),indent=1)
WIND=("WIND: a light wind blows from picture LEFT (the house side) toward picture RIGHT (down the lane) in every outdoor panel: her wavy hair has a few strands lifted toward the right, her skirt hem swings a little to the right, her umbrella canopy tips a little to the left into the wind, tree leaves lean right, a few wet leaves skate right on the road. His soaked hair and tee are heavy: only the loose fringe tips move a little. Light, never a storm: no flapping clothes, no inside-out umbrella. ")
HANDS=("HER HANDS, seen from BEHIND: her RIGHT hand holds the umbrella shaft on the picture RIGHT side of her back; her LEFT hand is in her LEFT jacket pocket on the picture LEFT side of her back, that elbow bent out to the picture left. One elbow on each side of her back; never two hands on the same side. ")
DRY=("the road near her boots is only a slightly less shiny, less rippled patch that fades unevenly into the wet road, with NO clean edge and NO ring of drops; a few irregular drips fall from the umbrella rim at random spots, and puddles cross into the patch.")
