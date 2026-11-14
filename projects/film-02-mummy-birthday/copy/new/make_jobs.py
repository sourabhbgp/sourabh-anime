import json
C="projects/film-02-mummy-birthday/chars/"
O="projects/film-02-mummy-birthday/copy/video/assets/img/"
N="projects/film-02-mummy-birthday/copy/new/w/"
LEAD=C+"lead-sheet-C.png"
MUM={"morning":C+"mummy-sheet-E.png","evening":C+"mummy-sheet-evening-d.png","night":C+"mummy-sheet-night-d.png"}
FACE=C+"mummy-face-D2.png"
LIGHT={"morning":"warm late-morning sunlight","evening":"evening: dusk sky in the windows, warm indoor lamps","night":"night: dark, lamp or screen glow only, as in image 1"}
HEAD=("Image 1 is one vertical frame of our animated film (a 9:16 phone reel). We are remaking the film for a WIDE 16:9 screen. "
"Draw ONE 16:9 frame of the SAME moment: same place and room, same people, same action, pose, expression and eyelines, same light and "
"time of day, same shot size family (a wide stays wide, a medium stays medium, a close insert stays close). But COMPOSE IT FOR 16:9 "
"like a film frame, as the composition note says: rule of thirds (the subject on a third line, not centred, looking into the open "
"space), depth in three layers (at most one soft, dark foreground item at a side edge, never over a face or hands; the subject; a "
"lit background), camera looking into the corner of the room, floor visible, faces in the upper third. Characters about half the "
"frame height or less in wides and mediums. No new people, no text.\n\n")
TAIL=("\n\nKeep image 1's head turns, eyelines (who looks at whom, which direction) and expressions EXACTLY. "
"STYLE: the clean cel-shaded 2D anime style of the character sheets, {light}. No text, letters or numbers anywhere; phone and computer screens blank and plain.")
def who(chars,tod):
    s=[];refs=[]
    if "m" in chars:
        refs+= [MUM[tod],FACE]
        dress={"morning":"rani-pink Banarasi saree with a broad gold border, matching blouse, gold bangles, jhumkas, bun with jasmine gajra",
               "evening":"plain sage-green cotton saree with a thin maroon border, maroon blouse, a few bangles, small studs, neat low bun, no flowers",
               "night":"lilac floral cotton nightie, one long braid over the shoulder, a few bangles"}[tod]
        s.append(f"Any woman in image 1 (even only her hands, arm or saree) becomes the mother in the woman's sheet and face reference: her face, hair, build and outfit ({dress}); a mother of about 38 to 40, never girlish.")
    if "b" in chars:
        refs+= [LEAD]
        s.append("Any boy or young man in image 1 (even small in the background, or only his hands, arms or feet) becomes the young man in the lead sheet: his face, spiky black hair, yellow left eye and brown right eye, skin and average build, navy t-shirt with mustard collar and cuffs, black shorts, barefoot indoors. Keep any earbud or headphones image 1 shows on him, worn the same way.")
    return refs," ".join(s)
J=[]
def job(name,src,chars,tod,note,ref_override=None,out=None):
    refs,ctext=who(chars,tod)
    p=HEAD+("CHARACTERS: "+ctext+" Each in image 1's EXACT pose, place, size and action.\n\n" if ctext else "")+"THIS FRAME: "+note+TAIL.format(light=LIGHT[tod])
    J.append({"id":name,"refs":[ref_override or O+src]+refs,"out":out or N+name+".png","prompt":p})
W1=[
("s1a-calendar","v8/s1a-calendar.png","","morning","INSERT. The wall calendar on the RIGHT third, a soft dark doorframe edge at the left edge as foreground, warm sun on the wall, a potted plant low left. Calendar grid blank."),
("s1a-wide","v8/s1a-wide.png","b","morning","WIDE ESTABLISHING of the hall, camera at standing eye height looking into the corner. He lies full length on the olive sofa on the LEFT third, phone held up over his face, white earbud in. The right two-thirds: the open hall floor and the closed door of her bedroom, sunlit and empty (she will come out of it). A soft dark leaf in the right-edge foreground."),
("s1a-beta","v8/s1a-beta.png","b","morning","MEDIUM, slightly high angle. His head on the cushion on the LEFT third, his body stretching right along the sofa, eyes on his phone, bored and careless, mouth CLOSED, white earbud in. Room soft behind."),
("s1a-twirl","v8/s1a-twirl.png","bm","morning","MEDIUM-WIDE, her full figure head to feet on the RIGHT third, both hands lifting the pallu to show off the saree. His bare feet and the sofa arm as a soft foreground at the LEFT edge. She looks LEFT and DOWN across the open middle of the frame at his feet: warm proud smile, mouth CLOSED, eyes open on him. Her bedroom door behind her."),
("s1b-ask","v8/s1b-ask.png","bm","morning","SAME SETUP as a medium-wide from the sofa side: her on the RIGHT third, handbag on her shoulder, holding its strap; his bare feet and the sofa arm soft foreground at the LEFT edge. Head turned LEFT, eyes LEFT and DOWN on him: hopeful, mouth CLOSED."),
("s1b-two","v8/s1b-two.png","bm","morning","WIDE TWO-SHOT in depth: he lies on the sofa further back on the LEFT third, phone in both hands, white earbud; she stands nearer and bigger on the RIGHT third with her handbag, looking down at her phone, a little let down. Open floor between them."),
("s3h-give","v8/s3h-give.png","bm","morning","MEDIUM-WIDE. She has just come in through the front door on the LEFT third, holding a white sweets box out toward him, happy, mouth CLOSED; he stands further back on the RIGHT third, half turned away, with his phone. The front door open behind her, sunlight."),
("s3h-wave","v8/s3h-wave.png","bm","morning","MEDIUM-WIDE in depth: he is nearer on the RIGHT third, phone in one hand, the other raised in a careless wave, grinning, mouth CLOSED; she is further back on the LEFT third by the sofa with the sweets box, watching him."),
("s3h-hands","v8/s3h-hands.png","m","morning","CLOSE INSERT from slightly above: her hand with gold bangles sets the white sweets box on the wooden coffee table on the LEFT third; the olive sofa soft behind."),
("s3h-hurt","v8/s3h-hurt.png","bm","morning","MEDIUM-WIDE, slightly high angle: she stands nearer on the LEFT third by the coffee table, hands together, head bowed, hurt and quiet; he is small and far on the RIGHT third at the window, back half turned, on his phone. Empty floor between them."),
("s4i-look","v8/s4i-look.png","bm","morning","MEDIUM-WIDE: she stands by the sofa on the LEFT third looking down at the phone in both hands, a soft hopeful smile; he stands small and far on the RIGHT third by the window, back to her."),
("s4i-ots","v8/s4i-ots.png","bm","morning","OVER HER SHOULDER: her bun with jasmine, a jhumka and the pink saree shoulder big and soft at the LEFT; her hand holds the phone (blank grey screen) in the lower left-centre; her son small and sharp on the RIGHT third at the window."),
("s4i-pillow","v8/s4i-pillow.png","","morning","CLOSE INSERT: the white sweets box and a wilted jasmine gajra on the coffee table on the RIGHT third; the olive sofa soft behind, empty space at left."),
("hk-still","v9c/hk-still.png","m","evening","FRAME WITHIN A FRAME from the kitchen doorway: the dark doorframe at the LEFT edge as foreground; she stands at the stove on the RIGHT third, back to us, head bowed, very still; one warm lamp pool on her, the dusk-blue window beyond."),
("hk-floor","v9c/hk-floor.png","m","evening","LOW FLOOR-LEVEL INSERT: her bare feet and saree hem on the LEFT third; a steel ladle fallen on the tiles with spilled kheer around it in the centre-right."),
("hk-grip","v9c/hk-grip.png","m","evening","CLOSE: her hand with bangles grips a steel ladle in a big steel pot of kheer on the RIGHT third, blue gas flame below, soft steam; the counter soft behind."),
("s5k-call","v9c/s5k-call.png","m","evening","MEDIUM-WIDE in the kitchen from the far corner: she stands at the stove on the RIGHT third, turning toward the kitchen doorway on the frame LEFT (open space between her and the doorway), calling her son, hopeful smile, mouth CLOSED. Dusk window behind her."),
("s5k-cover","v8/s5k-cover.png","m","evening","CLOSE INSERT: her hands set a domed steel cover over a steel thali (a bowl of kheer and two kaju katli) on the counter on the RIGHT third."),
("s5r-angry-b","v8/s5r-angry-b.png","b","evening","MEDIUM, slightly low angle: his room, he sits at the desk in a gaming chair on the RIGHT third, black over-ear headphones HALF on, turned toward the door on frame LEFT, snapping, angry, mouth CLOSED; the monitor glows blank beside him, desk lamp."),
("s5r-door","v8/s5r-door.png","bm","evening","OVER HIS SHOULDER toward the door: his head with headphones half on, dark and soft, at the RIGHT edge foreground; she stands in his doorway on the LEFT third, framed by the doorframe, lit hall behind her, hurt."),
("s5r-hand","v8/s5r-hand.png","b","evening","CLOSE over his shoulder: his hand on the mouse on the LEFT third, keyboard, desk lamp; the big blank monitor on the right two-thirds."),
("s5r-ots-b","v8/s5r-ots-b.png","b","evening","OVER HIS SHOULDER: his head with headphones soft at the LEFT, the monitor (blank pale screen) and keyboard on the right two-thirds."),
("s6a-bed-sad","v8/s6a-bed-sad.png","m","night","LOW ANGLE at mattress height, her dark bedroom: she lies on her side on the RIGHT third, her face lit by the phone she holds, very sad, eyes dry; the dark empty room fills the left two-thirds."),
("s6a-switch","v8/s6a-switch.png","m","night","WIDE of her bedroom, bedside lamp on: she stands small at the wall switch by the door on the RIGHT third, about to turn off the light; the bed in the left foreground, soft."),
("s6a-thumb","v8/s6a-thumb.png","m","night","CLOSE: her hand with bangles holds a phone (blank pale screen, large and clear) over the flowered bedsheet on the LEFT-centre, thumb on the screen."),
("s7a-game-b","v8/s7a-game-b.png","b","night","MEDIUM, his room at night: he sits at the desk on the LEFT third leaning in, scowling, chin on hand, headphones half on; monitor glow on him from the right; the covered thali and a dark phone on the desk; dark window behind."),
("s7a-phone","v8/s7a-phone.png","b","night","CLOSE INSERT: his hand reaches for a phone lying lit on the desk (blank pale screen) on the LEFT third; keyboard and the steel dome beside it."),
("s7b-cover-closed","v8/s7b-cover-closed.png","b","night","CLOSE: his hands on the domed steel cover over the thali on the desk, RIGHT third, about to lift it; lamp glow."),
("s7b-guilt2","v8/s7b-guilt2.png","b","night","MEDIUM-WIDE, HIGH angle from the bed side: he sits at the desk on the RIGHT third, headphones round his neck, both hands in his hair, head bowed, guilt, eyes dry; the dark room fills the left."),
("s8a-clock","v8/s8a-clock.png","","night","The dark hall: a round wall clock with a BLANK face (no numbers, no hands) on the RIGHT third, dark wall as negative space on the left."),
("s8a-door","v8/s8a-door.png","","night","FRAME WITHIN A FRAME from his doorway: dark doorframe edges at both sides; the dark hall beyond, her shut bedroom door on the RIGHT third with a thin warm line of light under it."),
]
for n,s,c,t,note in W1: job(n,s,c,t,note)
# s6-photo: a portrait photo shown on her phone screen, stays 9:16
refs,ctext=who("b","morning")
J.append({"id":"s6-photo","aspect":"9:16","refs":[O+"v8/s6-photo.png"]+refs,"out":N+"s6-photo.png","prompt":"Edit image 1, an old printed photo, keep its vertical layout, colours and crayon card exactly. Replace ONLY the boy: he becomes the young man of image 2 as a 7-year-old schoolboy (same face shape, spiky black hair, yellow left eye and brown right eye), gap-toothed grin, white school shirt with tie, holding up the crayon card. Keep the card's handwritten words 'Happy Birthday Mummy' exactly. Clean cel-shaded 2D anime style."})
W2=[  # edits of wave-1 outputs: identical frame, one change
("s1b-falter","s1b-ask","bm","morning","Keep EVERYTHING identical to image 1 (room, framing, body, clothes, light). Change ONLY her face: her smile fading, lips closed, eyes still on him, a little hurt (not crying)."),
("s1b-odd","s1b-ask","bm","morning","Keep EVERYTHING identical to image 1. Change ONLY her face: smile gone, lips pressed, mouth corners down, one eyebrow up, a little let down, eyes still LEFT and DOWN on him."),
("s3h-busy","s3h-wave","bm","morning","Keep EVERYTHING identical to image 1 except him: his waving hand comes down, eyes on his phone, a closed careless grin."),
("s5k-hurt","s5k-call","m","evening","Keep EVERYTHING identical to image 1. Change ONLY her face: the smile drained, hurt, eyes lowered, lips closed. No blush, no tears."),
("s5k-spoon","hk-still","m","evening","Keep EVERYTHING identical to image 1 (camera, doorframe, kitchen, light) except her: she stands at the stove with her back to us, head up, stirring the pot with a steel ladle in her right hand."),
("hk-open","hk-grip","m","evening","Keep EVERYTHING identical to image 1 except: her hand has opened and let go; the ladle is gone from her hand (fingers spread, just released)."),
("hk-floor-empty","hk-floor","m","evening","Keep EVERYTHING identical to image 1 except: remove the ladle and the spilled kheer; clean tiles."),
("s6a-dark","s6a-bed-sad","m","night","Keep EVERYTHING identical to image 1 except: the phone is off and lowered, her eyes closed, the room darker."),
("s7a-freeze","s7a-game-b","b","night","Keep EVERYTHING identical to image 1 (camera, room, desk, light) except him: eyes wide, frozen, both hands sliding the headphones down to his neck, sitting up."),
("s7b-cover-lifted","s7b-cover-closed","b","night","Keep EVERYTHING identical to image 1 except: his hands lift the dome up and back, revealing a bowl of kheer and two kaju katli on the thali."),
]
J2=[]
for n,base,c,t,note in W2:
    refs,_=who(c,t)
    J2.append({"id":n,"refs":[N+base+".png"]+refs,"out":N+n+".png","prompt":note+" Same 16:9 frame, same scale. Same style. No text anywhere."})
json.dump({"defaults":{"aspect":"16:9"},"jobs":J},open("projects/film-02-mummy-birthday/copy/new/jobs-w1.json","w"),indent=1)
json.dump({"defaults":{"aspect":"16:9"},"jobs":J2},open("projects/film-02-mummy-birthday/copy/new/jobs-w2.json","w"),indent=1)
print(len(J),len(J2))
