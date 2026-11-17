import json
B="projects/thoda-waqt-hi/board/frames/"
R="projects/thoda-waqt-hi/refs/lead-s2-master.png"
HIM=("HIM (the lead): face exactly as the attached close-up master (yellow-gold RIGHT eye = picture LEFT when he faces us, brown left eye), "
 "about 20, adult, average build, shoulders a bit broad, head the right size for the body; clothes EXACTLY as the attached jacket sheet: the washed mid-blue denim jacket OPEN, "
 "sleeves rolled once showing MUSTARD inner cuffs, over the NAVY ringer tee with a mustard collar, black shorts, white flip-flops; spiky black hair DRY, a little combed; head UP so both eyes read. "
 "Strong and open, adult: no smirk, no single raised brow, chin not lifted, no hunch. ")
FR=("FRIENDS exactly as the attached friends sheet: A = figure 1 (shorter, stocky, round face, brown quiff with faded sides, plain BRICK-RED crew tee, blue jeans, black slides, wooden bead bracelet on his LEFT wrist); "
 "B = figure 5 (taller, slim, black hair swept back, PALE BLUE half-sleeve shirt open over a white tee, khaki chinos, white sneakers, red thread on his RIGHT wrist). ")
SEAT=("SEATING (never flip): they sit on the old weathered bench FACING THE ROAD (toward the camera side). HIM at the bench's TREE end = picture LEFT; A directly on his left = picture RIGHT of him, shoulders nearly touching; "
 "B on the blue plastic stool at the bench's KIOSK end (picture right), turned toward them. ")
PLACE=("THE PLACE = the attached spring stall picture (months later): a plain SAFFRON-ORANGE tarp on bamboo poles (no blue-white stripes anywhere), the kiosk painted MINT GREEN with a mango-leaf toran along its front edge, "
 "a marigold string on each bamboo pole, the grey-haired uncle in a faded sky-blue shirt WIPING a steel glass with his towel, a glass-front box of golden fried bondas on the counter, the steaming kettle, bananas, "
 "the rain tree in fresh light yellow-green leaves with small pink powder-puff flowers, the whitewashed compound wall, the green bicycle with a front basket at the kerb. "
 "About 5:30 pm, warm low sun from picture LEFT, long soft shadows to the right, dappled leaf light, kettle steam backlit gold, bulb OFF. ")
TAIL=("Glasses are small steel-rimmed clear glass tumblers of milky tea, each held with the fingers wrapped round the glass. Every hand has five fingers and joins its own arm; no third hand; nobody floats or sinks into the bench. "
 "Eyes dry, no tears, no wet streaks or shine on the cheeks. Style: rich illustrated anime, clean ink outline, natural warm colours, the same style as the attached pictures for people and place. No text, no numbers, no captions, no signboard. "
 "Thin black gutters between panels.")
HEAD="ONE image, 16:9 landscape: a SEQUENCE SHEET of FOUR tall portrait 9:16 panels side by side, left to right in time order, same locked camera in all four unless a panel says otherwise. "
jobs=[]
jobs.append(dict(id="S5SEQ-01",out="projects/thoda-waqt-hi/lead-options/frames/S5SEQ-01.png",
 refs=[B+"S0-stall-spring.png",B+"S0-friends.png",B+"S0-lead-jacket.png",R],
 note="S5-01 camera W wide, the lull, then his turn to A begins (4 panels)",
 prompt=HEAD+"CAMERA: exactly the framing of the attached spring stall picture (image 1): wide from across the road, tree at left, saffron tarp, bench across the lower middle with its seat about 62% down, mint kiosk at right, the green bicycle at the kerb bottom left, road in the bottom 18%. "
 "The three friends sit on that bench, people about a quarter of the frame height, head to toe visible. The bicycle stands at the kerb IN FRONT of the bench's left end but lower in the picture: its basket must stay clearly BELOW and in front of his feet, never overlapping his shins or knees. "
 +SEAT+PLACE+HIM+FR+
 "PANEL 1: B has just finished telling a story, his hands coming down, all three smiling. HIM upright facing the road, glass of tea in his LEFT hand at his left thigh, right hand loose on his right thigh, small closed smile. "
 "PANEL 2: the lull: all three still, smiling, glasses lowered after a sip (A's glass in his RIGHT hand on his knee, B's glass in his right hand on his knee, B's hands down); HIM facing the road, back straight, small easy smile, brows relaxed and level, lids high. "
 "PANEL 3: HIM starting to turn: his head and shoulders turned about a third of the way from the road toward A (picture right), eyes already moving to A; everyone else unchanged. "
 "PANEL 4: HIM two-thirds turned toward A, head and torso three-quarter to picture right, mouth just opening to speak, right hand starting to lift from his thigh; A starting to look at him. "+TAIL))
jobs.append(dict(id="S5SEQ-02",out="projects/thoda-waqt-hi/lead-options/frames/S5SEQ-02.png",
 refs=[B+"S3-07a.png",B+"S0-stall-spring.png",B+"S0-friends.png",B+"S0-lead-jacket.png",R],
 note="S5-02 camera T, the S3-07a rhyme: he turns to A and asks (4 panels)",
 prompt=HEAD+"CAMERA: EXACTLY the camera and framing of image 1 (an earlier visit to the same bench: medium two-shot from the canopy down to the KNEES, the bench plank across the bottom, HIM at LEFT with his head about 27% across and 41% down, A at RIGHT with his head about 73% across, 45% down, the tree trunk and bamboo pole at the left edge, the kettle behind between them, the house with the black water tank at the top right). "
 "Keep image 1's camera, layout and the men's sizes, but the place is now MONTHS LATER as image 2 shows: replace image 1's blue-white striped tarp with the plain saffron-orange tarp, the blue kiosk is now mint green with a mango-leaf toran, the jars stay, add the glass box of bondas; fresh light leaves with a few pink puffs at the top. "
 "B sits small and soft behind them at the far right on the blue stool, looking at them. "+SEAT+PLACE+HIM+FR+
 "PANEL 1: the end of his turn: HIM still about 20 degrees short of facing A, head and torso turning from the road toward A, eyes already on A, mouth open on the first word, right hand rising from his thigh; glass in his LEFT hand on his left thigh. A, glass held in BOTH hands at his chest, looking ahead. "
 "PANEL 2: HIM settled, turned three-quarter to picture right toward A, head tilted slightly toward A, both brows lifted a little (interest), eyes bright and open on A, lids high, mouth open mid-word with both corners a little up; his RIGHT hand open palm-up ACROSS HIS CHEST toward A at chest height (an asking gesture); glass in his LEFT hand on his left thigh. A turning to him: brows up, eyes a little wider, a warm surprised smile starting, mouth closed. "
 "PANEL 3: HIM finished asking: mouth closed in a warm small smile, right hand lowering, eyes on A. A pleased, half-turned to him, smiling, glass in both hands at his chest. "
 "PANEL 4: A starts to answer: A's mouth open on a word, smiling, glass in both hands; HIM listening, small smile, right hand back on his right thigh, glass still in his LEFT hand. "+TAIL))
jobs.append(dict(id="S5SEQ-03",out="projects/thoda-waqt-hi/lead-options/frames/S5SEQ-03.png",
 refs=[B+"S0-stall-spring-reverse.png",B+"S0-stall-spring.png",B+"S0-friends.png",B+"S0-lead-jacket.png",R],
 note="S5-03 he listens and the real smile comes: panels 1-2 camera O (plan), panels 3-4 staging B (low medium single)",
 prompt=HEAD+"Panels 1 and 2 are camera O; panels 3 and 4 are an ALTERNATIVE staging (camera B) of the same two moments. "+SEAT+PLACE+HIM+FR+
 "CAMERA O (panels 1, 2): on the footpath at the bench's kiosk end, beside A's LEFT shoulder, at seated head height, looking ALONG the bench toward its tree end at HIM: the background is image 1 (the view along the bench: the rain-tree trunk and its canopy behind him, the whitewashed wall running away at picture right, the green bicycle and the lane soft at picture left). "
 "Picture RIGHT foreground: A's LEFT shoulder and upper arm in the brick-red tee and the back of A's head (brown quiff, faded side) turned left toward him, soft and dark, at most a quarter of the frame, never covering his face or hands. "
 "HIM mid LEFT, waist up, head about 36% across and 38% down, three-quarter facing the camera, leaning a little toward A, forearms on his thighs, the glass of tea held in BOTH hands between his knees. "
 "The low sun is hidden behind the canopy ahead: a warm rim on his hair and shoulder, his FACE fully and evenly lit by warm bounce light, no shade band across the eyes, no lens flare. "
 "PANEL 1 (O): attentive: brows relaxed and slightly lifted, eyes on A (frame right), lids high, iris fully visible, mouth closed and soft, corners a touch up. "
 "PANEL 2 (O): the same drawing, only his face changes: a REAL warm smile: lower eyelids pushed up, eye crinkle, cheeks lifted, both mouth corners up, lips parted showing a little of the upper teeth, brows relaxed; not a wide laugh, eyes not shut. "
 "CAMERA B (panels 3, 4): a medium single from IN FRONT of him on the road side, slightly LOW (camera at his knee height, a little left of the bench centre): HIM waist up, three-quarter turned to picture right toward A, leaning a little toward A, glass in both hands between his knees; A's right arm and glass a soft edge at picture right; behind him the tree trunk, the saffron tarp edge and the canopy with pink puffs. "
 "PANEL 3 (B): attentive face as panel 1. PANEL 4 (B): the real warm smile as panel 2. "+TAIL))
jobs.append(dict(id="S5SEQ-04",out="projects/thoda-waqt-hi/lead-options/frames/S5SEQ-04.png",
 refs=[B+"S3-08b.png",B+"S0-stall-spring.png",B+"S0-friends.png",B+"S0-lead-jacket.png",R],
 note="S5-04 the laugh: panels 1-2 camera F three-shot (plan, staging C), panels 3-4 staging D (camera W wide)",
 prompt=HEAD+"Panels 1 and 2 are camera F; panels 3 and 4 are an ALTERNATIVE staging (camera W wide) of the same moment. "+SEAT+PLACE+HIM+FR+
 "CAMERA F (panels 1, 2): EXACTLY the camera and framing of image 1 (a three-shot from in front of the bench, from the tarp down to the knees: HIM at the LEFT, head about 20% across, 52% down; A in the MIDDLE, head about 52%, 56%; B at the RIGHT on the stool, head about 84%, 55%; the kiosk counter behind them with the kettle and steam at the left, the uncle in the middle, jars at right, bananas at the top right, the tree trunk at the left edge). "
 "Keep image 1's camera, layout and sizes, but the place is now MONTHS LATER as image 2 shows: the plain saffron-orange tarp instead of the blue-white stripes, the kiosk mint green with a mango-leaf toran, the uncle WIPING a glass with his towel (not pouring), the box of bondas, fresh leaves with a few pink puffs at the top left. A wears the BRICK-RED tee now (not image 1's olive shirt). "
 "PANEL 1 (F): A delivering his punch line, mouth open, one hand out explaining, his glass in his RIGHT hand on his knee; B starting to laugh; HIM smiling wide, eyes on A, glass of tea in his RIGHT hand on his right thigh. "
 "PANEL 2 (F): the laugh: B laughing, head back, both hands up (his glass set on the stool's edge); A laughing, mouth open; HIM laughing lightly, head tipped a little back, eyes crinkled, open smile, his LEFT hand resting on A's RIGHT (near) shoulder, the glass in his RIGHT hand on his right thigh; laughing WITH them, not a smirk. "
 "CAMERA W (panels 3, 4): the wide framing of image 2 (from across the road, tree at left, bench across the lower middle, mint kiosk at right, the bicycle at the kerb bottom left with its basket clearly BELOW his feet, road in the bottom 18%), people about a quarter of the frame height. "
 "PANEL 3 (W): the same laugh as panel 2, small in the wide: B hands up, A laughing, HIM head a little back, left hand on A's near shoulder. PANEL 4 (W): a moment later, the laugh settling, all three smiling, glasses back on their knees, the uncle wiping a glass. "+TAIL))
for j in jobs: j["aspect"]="16:9"
json.dump({"board":"projects/thoda-waqt-hi/lead-options","jobs":jobs},open("projects/thoda-waqt-hi/lead-options/jobs/jobs-s5seq.json","w"),indent=1)
print("ok")
