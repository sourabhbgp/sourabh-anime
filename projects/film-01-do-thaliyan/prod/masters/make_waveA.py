import json,re
P="projects/film-01-do-thaliyan/"
cams={}
for l in open("board/STAGE-SHEET.md"):
    m=re.match(r"\| ([A-Z0-9-]+) \| (.+) \|\s*$",l)
    if m and m.group(1)!="Code": cams[m.group(1)]=m.group(2)
NIGHT="painted cinematic background in exactly the style of the attached LOOK-B night picture: deep blue-green night, soft depth haze, the bare bulb by the door the only warm light; no moon, no lit window anywhere."
MORN="painted cinematic background in exactly the style of the attached LOOK-B morning picture: pale low sun through thin mist, cool shadows warming, dew; the bulb by her door still on and weak."
FIX=("THE PLACE (fixed): the last house on a dirt village lane in flat north India; small plaster house, low corrugated TIN roof, one old wooden door, no window; "
"a narrow raised cement verandah one step above the lane; two woven mats END TO END in ONE ROW along the foot of the wall: door, one step of bare floor, HER mat, a hand's gap, HIS mat, the wooden post at the lane-end front corner; "
"past the post the gap: neem tree, bamboo clump, round straw stack, a small shut house with a padlock, a pole with a sagging wire, a far small cold street light. "
"The attached WIDE-N picture is the approved floor plan of this exact set: match it.")
jobs=[]
def job(id,cam,ref,state,morning=False,amma=False,extra=""):
    refs=[P+"board/frames-ek/"+ref+".png",P+"prod/masters/WIDE-N.png",P+("prod/look/LOOK-B-morning.png" if morning else "prod/look/LOOK-B-night.png")]
    who="NO people, NO hands, NO animals."
    if amma:
        refs+= [P+"prod/look/AMMA-colour-sheet.png",P+"prod/look/LOOK-A-face.png"]
        who="The only person is Amma as described; her figure in flat TV-anime cel (style of the LOOK-A picture), matching the attached AMMA colour sheet exactly; no other people, no tears."
    p=(f"SET MASTER for a Japanese 2D anime film, full colour, 16:9, background painting: {MORN if morning else NIGHT} "
       f"{who} NO painted steam, moths, mist or dust (added later as overlays). No text, letters or numbers. "
       f"Keep the camera and composition of the FIRST attached picture (a greyscale storyboard panel) but leave out every person, hand and animal in it. "
       f"CAMERA {cam}: {cams[cam]} {FIX} STATE: {state} Steel plates, a BRASS lota. {extra}")
    jobs.append({"id":id,"aspect":"16:9","out":P+f"prod/masters/{id}.png","refs":refs,"prompt":p})
job("DOOR-N","DOOR","S1-01-P1","Door CLOSED, bulb on, the door end of her mat bare.")
job("LOW-N","LOW","S1-02-P1","Door OPEN: plain dark opening, dim warm room beyond, soft wedge of room light on the floor in front of the door only. Her mat bare.")
job("TOP-N","TOP","S1-03-P1","Both mats EMPTY (no plates), the brass lota full on his mat, on the wall side of his plate place.")
job("P2-N","P2","S1-04-P2","His steel plate on the NEAR end of his mat, FULL and hot (rice, roti, dal), brass lota on the wall side of the plate.")
job("LAP-N","LAP","S1-09-P1","Her own folded legs in her saree and her two hands resting in her lap, still; her plate full at the top of the picture on her mat.",amma=True)
job("FACE-N","FACE-N","S1-10-P1","Background ONLY: no face, no person: the empty dark night with a few soft out-of-focus leaves, a faint warm glow from the right edge. A plain backdrop for a close-up.")
job("POV-N","POV","S1-11-P1","His plate FULL on his mat in the bottom right corner, brass lota beside it on the wall side.")
job("HIGH-N","HIGH","S1-21-P1","Her door SHUT; his plate full and cold on his mat, her mat bare; the small pool of warm bulb light.")
job("HAND-N","HAND","S1-24-P4","The near rim of his plate, FULL and cold (rice, roti, dal), on his mat; the bare end of his mat; the foot of the post at the left edge. Wide enough to allow a slow camera travel to the right.")
job("BULB-N","BULB","S1-08-P2","Bulb on, steady, no moths.")
job("DOG-N","DOG","S1-12-P1","The empty lane at night, no dog.")
job("LATCH-N","LATCH","S1-20-P2","Door SHUT, a hair of warm light at its edge; NO chain drawn (the chain is a separate layer).")
job("ROOSTER","ROOSTER","S1-27-P1","The straw stack empty, no bird.",morning=True)
job("PUMP","PUMP","S1-28-P1","The hand pump and its bucket, nobody at it.",morning=True)
job("ARRIVE","ARRIVE","S1-34-P1","The empty lane in mist, nobody on it.",morning=True)
job("V-FACE","V-FACE","S1-37-P1","Background ONLY: no man, no person: the soft misty lane, bamboo, the padlocked house, out of focus. A plain backdrop for a close-up.",morning=True)
job("WHEEL","WHEEL","S1-35-P1","His mat with his plate EMPTY and clean, the brass lota on the lane side of it with a wet ring where it stood; no bicycle.",morning=True)
job("OTS","OTS","S1-36-P1","No milkman, no Amma: the post, his mat with the empty clean plate and the brass lota on its lane side, her mat bare, the open doorway, empty.",morning=True)
json.dump({"jobs":jobs},open("prod/masters/jobs-waveA.json","w"),indent=1)
print(len(jobs),"jobs")
