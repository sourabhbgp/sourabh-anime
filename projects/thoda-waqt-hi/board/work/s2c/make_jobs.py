# Scene 2 variation C full-size frame jobs. Usage: make_jobs.py OUT.json ID [ID ...]
import json, sys
P='projects/thoda-waqt-hi'; BD=f'{P}/board'; F=f'{BD}/frames'; W=f'{BD}/work/s2c'
k=json.load(open(f'{BD}/konte.json'))
notes={p['img'][7:-4]:p['note'] for c in k['cuts'] if c['id'].startswith('S2-1') for p in c['panels']}
HERO=f'{W}/HERO-REF.png'; MF='brand/characters/lead/master-face.png'; STY=f'{F}/S1-03c.png'; S1=f'{W}/S1-HERO-REF.png'
REFTXT={
 'cell':"the APPROVED storyboard cell for this frame: copy its placement, poses, camera and framing (it is a rough: redraw it at full quality)",
 'hero':"HIS hero reference sheet: top row his master face and four approved angles (front, three-quarter, head bowed, quiet sad), bottom his approved body build (about 8 heads tall, average, oversized tee) and his sheet for THIS morning (damp tee, half-dried hair, bare feet). He must look exactly like this person in every detail: face shape, wide jaw, eyes, hair, build",
 'mf':"his master face (copy the face exactly)",
 'room':"the approved room master (the map: every object where it is)",
 'mother':"his mother's approved sheet (copy her face, braid, saree exactly)",
 'style':"an approved frame from Scene 1 of this film: match its rich illustrated anime style, line weight, eye drawing and finish (NOT its night light or rain)",
 'plate':"the frame to EDIT",
}
def job(fid, refs, head, extra=""):
    lines=' '.join(f"Image {i+1} is {REFTXT[r]}." for i,(r,_) in enumerate(refs))
    prompt=(f"Portrait 9:16 vertical film frame. {lines} {head} FRAME {fid}: {notes[fid]} {extra} "
            "HIM: he must look exactly like the young man of the Scene 1 reference sheet (attached): the Scene 1 face (slightly long face, slim defined jaw, the same eyes, nose and mouth) and the Scene 1 rendering (fine ink lines, soft painted shading). BUILD as Scene 1 (measured on S1-02a): his shoulder width is only about 1.6 times the width of his head including the hair (about 2.8 times the width of his face): NARROW, gently SLOPING shoulders, a thin neck, thin upper arms and wrists, a slim lean chest, no muscle at all; the oversized navy tee hangs LOOSE off his shoulders with soft folds and drop-shoulder seams. The tee is DAMP, not wet: MATTE cloth with a few darker damp patches on the shoulders and sleeves, NO gloss, NO shine, NO wet sheen; skin dry. The output is a tall 9:16 portrait. Quality: a finished full-detail frame, the hero exactly like his references (the GOLD eye is his RIGHT eye on picture LEFT, the dark BROWN eye on picture right), head the right size for his body. Nothing photo-real. No text, no numbers, no borders.")
    return {"id":fid,"prompt":prompt,"out":f"{F}/{fid}.png","note":notes[fid][:140],"refs":[p for _,p in refs]}
cell=lambda q,n: f'{W}/cells/{q}-{n}.png'
J={
 'S2-11a': lambda: job('S2-11a',[('cell',cell('Q1C',1)),('mf',MF),('room',f'{F}/S0-bedroom.png'),('s1',S1)],"A full-size frame of a film scene."),
 'S2-12b': lambda: job('S2-12b',[('cell',cell('Q1C',5)),('mf',MF),('mf',MF),('room',f'{F}/S0-bedroom.png'),('s1',S1)],"A full-size frame of a film scene."),
}
REFTXT['seq1']="ONLY a framing reference for an extreme eye close-up from Scene 1 (its middle panel): copy the framing, not its night light or the water drops"
REFTXT["layout"]="the previous draft of this same frame: keep its placement, poses and contacts, but redraw it as a tall 9:16 portrait and fix him"
REFTXT["s1face"]="his Scene 1 close-up (copy this face, neck and shoulder width exactly)"
REFTXT["s1"]="the young man in four APPROVED frames from Scene 1 of this film: he must look exactly like THAT young man (face, slim build, rendering)"
REFTXT['prev']="the frame just before this one in the same scene (keep the same person, size, clothes and place)"
def edit(fid, plate, more=(), head="Edit image 1: keep EVERYTHING identical (camera, framing, room, light, every person, face, size and position) and change ONLY what this note says."):
    more=list(more)+[('s1',S1)]
    return job(fid,[('plate',f'{F}/{plate}.png')]+more[:4],head)
J.update({
 'S2-12a': lambda: job('S2-12a',[('plate',f'{F}/S2-12b.png'),('seq1',f'{P}/lead-options/frames/SEQ1-P3.png'),('mf',MF),('s1',S1)],"Draw a sharp, full-detail EXTREME CLOSE-UP crop of image 1 (the same face, hair strands, eyes, expression and light), framed like image 2's middle panel."),
 'S2-11b': lambda: edit('S2-11b','S2-11a',[('mother',f'{F}/S0-mother.png'),('cell',cell('Q1C',2))]),
 'S2-11c': lambda: edit('S2-11c','S2-11b',[('cell',cell('Q1C',3)),('mf',MF)]),
 'S2-13a': lambda: job('S2-13a',[('cell',cell('Q2C',1)),('mother',f'{F}/S0-mother.png'),('room',f'{F}/S0-bedroom.png'),('s1',S1)],"A full-size frame of a film scene."),
 'S2-13b': lambda: edit('S2-13b','S2-13a',[('cell',cell('Q2C',2))]),
 'S2-14a': lambda: job('S2-14a',[('cell',cell('Q2C',3)),('mf',MF),('mother',f'{F}/S0-mother.png'),('room',f'{F}/S0-bedroom.png'),('s1',S1)],"A full-size frame of a film scene."),
 'S2-14b': lambda: edit('S2-14b','S2-14a',[('cell',cell('Q2C',4))]),
 'S2-14c': lambda: edit('S2-14c','S2-14b',[('cell',cell('Q2C',5))]),
 'S2-15a': lambda: job('S2-15a',[('cell',cell('Q3C',1)),('mf',MF),('mother',f'{F}/S0-mother.png'),('prev',f'{F}/S2-14c.png'),('s1',S1)],"A full-size frame of a film scene."),
 'S2-15b': lambda: edit('S2-15b','S2-15a',[('mf',MF)]),
 'S2-16a': lambda: job('S2-16a',[('cell',cell('Q4C',1)),('mf',MF),('mother',f'{F}/S0-mother.png'),('prev',f'{F}/S2-14c.png'),('s1',S1)],"A full-size frame of a film scene."),
 'S2-16b': lambda: edit('S2-16b','S2-16a',[('cell',cell('Q4C',2))],"Edit image 1: the same camera, framing, room and light, the same two people (faces, sizes, clothes); only their two bodies move as this note says, posed like image 2."),
 'S2-16c': lambda: edit('S2-16c','S2-16a',[('cell',cell('Q4C',3))],"Edit image 1: the same camera, framing, room and light, the same two people (faces, sizes, clothes); only their two bodies move as this note says, posed like image 2."),
 'S2-16d': lambda: edit('S2-16d','S2-16a',[('cell',cell('Q4C',4))],"Edit image 1: the same camera, framing, room and light, the same two people (faces, sizes, clothes); only their two bodies move as this note says, posed like image 2."),
 'S2-16e': lambda: edit('S2-16e','S2-16d'),
})
J['S2-15a']=lambda: job('S2-15a',[('layout',f'{F}/S2-15a.png'),('s1',S1),('s1face',f'{F}/S1-02a.png'),('mother',f'{F}/S0-mother.png'),('room',f'{F}/S0-bedroom.png')],"A full-size frame of a film scene, a TALL 9:16 portrait: both of them from the waist up fit in the tall frame (he on the LEFT, she on the RIGHT, close together), with the wall, window and pictures above them and the bed below.")
out=sys.argv[1]; ids=sys.argv[2:]
json.dump({"defaults":{"aspect":"9:16","board":BD},"jobs":[J[i]() for i in ids]},open(out,'w'),indent=1,ensure_ascii=False)
print('wrote',ids)
