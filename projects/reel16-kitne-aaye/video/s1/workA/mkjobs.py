import json,sys
W='projects/reel16-kitne-aaye/video/s1/workA/'
def lock(who): return f"Edit image 1, a crop of a 2D anime film frame: {who}. This is the next animation drawing of the same held shot: every line of the head, hair, ears, nose, jaw, neck, clothes and background stays at exactly the same place and size, same crop, same flat cel colours, same ink line weight, same light. Do not move, turn or zoom anything. No tears, no red, no blush, no text. "
J=[]
def j(i,crop,who,p): J.append({'id':'r16A-'+i,'out':W+i+'.png','aspect':'1:1','prompt':lock(who)+p,'refs':[W+crop+'.png']})
B="a happy boy of 18 with spiky black hair, his picture-left eye golden yellow and his picture-right eye brown"
M="Change ONLY his mouth, everything else including eyes and brows stays untouched. "
j('b1_0','c01',B,M+"New mouth: lips closed in a wide happy smile, one clean curved ink line with both corners up, no teeth, at the place where the mouth is now.")
j('b1_M1','c01',B,M+"New mouth: a smiling mouth only a little open, about one third as tall as now, corners up, a thin strip of upper teeth, dark inside.")
j('b1_M3','c01',B,M+"New mouth: a happy 'ee' sound, wide grin with upper and lower teeth almost together, one thin white band of teeth, corners up, about one third as tall as now.")
j('b1_M4','c01',B,M+"New mouth: an 'oo' sound, small rounded open mouth, lips pushed forward, about half as wide as now and as tall as wide, dark maroon inside, no teeth, cheerful.")
j('b1_BR','c01',B,"Change ONLY his two eyebrows: lift them higher on the forehead into two smooth round joyful arches, the INNER ends raised, so that nothing slants down toward the nose, same thickness and black colour; they pass behind the hair strands. Eyes, mouth and hair stay untouched.")
j('b1_EC','c01',B,"Change ONLY his eyes: both eyelids closed in a natural quick blink, one soft downward-curved dark lash line per eye low in the eye, plain skin above it. Brows, mouth and hair stay untouched.")
P="a warm Indian father of about 50 with glasses, grey temples and a thick moustache"
j('p1_EC','c01p',P,"Change ONLY his eyes: both eyelids closed in a natural blink behind the glasses, one soft curved lash line each. Glasses, brows, mouth and moustache stay untouched.")
j('p1_JOY','c01p',P,"Change ONLY his brows and mouth: both eyebrows lifted higher in proud delight, and the smile under the moustache opens wider into a happy open-mouthed smile with upper teeth, corners up. Eyes stay open, kind, looking the same way. Glasses, moustache, head stay untouched.")
PM="Change ONLY his mouth under the moustache; moustache, glasses, eyes and brows stay untouched. "
j('p2_0','c02p',P,PM+"New mouth: lips closed in a warm smile, one curved ink line under the moustache, no teeth.")
j('p2_M1','c02p',P,PM+"New mouth: a smiling mouth a little open, half as tall as now, thin dark opening with a hint of upper teeth.")
j('p2_M2','c02p',P,PM+"New mouth: wide open for a loud happy 'aa' sound, clearly taller than now, upper teeth, tongue, dark inside, corners still smiling; the lower lip drops inside the jaw outline, the chin line stays.")
j('p2_M4','c02p',P,PM+"New mouth: a rounded 'oh' sound, small round open mouth about half as wide as now, dark inside, friendly.")
j('p2_BP','c02p',P,"Change ONLY his eyebrows and eyes: both eyebrows lifted high in proud delight, smooth round arches, eyes opened a little wider and shining, looking the same way (down to picture left). Mouth, moustache and glasses stay untouched.")
j('p2_BJ','c02p',P,"Change ONLY his eyebrows: a gentle teasing look, the eyebrow nearer to us (picture right) lifted clearly high in an arch, the other one relaxed and level. Eyes stay open, warm and loving, looking the same way. Not stern, not mocking. Mouth, moustache and glasses stay untouched.")
j('p2_EC','c02p',P,"Change ONLY his eyes: both eyelids closed in a natural blink behind the glasses, one soft curved lash line each. Everything else untouched.")
MU="an Indian mother of about 40, kind and natural, small round bindi, brown eyes"
j('m2_0','c02m',MU,"Change ONLY her mouth: lips closed in a soft listening smile, one gentle curved ink line, corners up, no teeth. Eyes, brows untouched.")
j('m2_EC','c02m',MU,"Change ONLY her eyes: both eyelids closed in a natural blink, one soft curved dark lash line each. Brows and mouth untouched.")
j('b2','c02b',B,"Two changes only. 1: his eyebrows: lifted higher into smooth round joyful arches, the inner ends raised, nothing slants down toward the nose, not angry, not cocky. 2: remove the thin pale white outline that runs round the outside of his hair: the black hair tips sit directly against the wall and the door. Hair shape, eyes, grin, shirt and background stay exactly where they are.")
j('s2_EC','c02s',"a happy little girl of 8 looking up to picture right, dark hair","Change ONLY her eyes: both eyelids closed in a natural blink, one soft curved dark lash line each. Brows and mouth untouched.")
B3="a boy of 18 with spiky black hair, head bent a little over a table, his picture-left eye golden yellow and his picture-right eye brown"
U="Change ONLY his eyebrows, eyes and mouth. "
j('b3_A','c03',B3,U+"He is happy and proud, looking up at his father, who sits out of the crop to the picture right: both irises moved to the right and up inside the eyes, eyes wide open and bright, brows lifted in soft round arches, mouth a happy open grin with upper teeth, corners up.")
j('b3_B','c03',B3,U+"The moment a joke hits him: the grin has stayed on his mouth but is smaller and stiff, upper teeth still showing, corners only a little up; the eyes have stopped smiling: open, still looking to the picture right at his father, upper lids level, pupils a little smaller; brows no longer lifted, flat, the inner ends just starting to rise. Not crying, not angry.")
j('b3_H','c03',B3,U+"He is lowering his eyes: upper eyelids two thirds down, a narrow band of both irises visible, looking down at the paper; inner ends of the brows raised; mouth closed, small and straight.")
j('b3_EC','c03',B3,"Change ONLY his eyes: both eyelids closed in a soft blink, one downward-curved dark lash line each, plain skin above. Brows and mouth untouched.")
j('b3_D','c03',B3,U+"He makes himself laugh along a moment late: mouth open in a small laugh 'ha', upper teeth showing, both corners clearly UP, cheeks lifted with a small smile line; eyes OPEN, looking to the picture right and up at his father, lower lids pushed up a little by the cheeks; but the inner ends of the brows stay raised and a little together, so the laugh is put on. Dry eyes, not crying.")
j('b3_D2','c03',B3,U+"He smiles along, put on: mouth closed in a smile, one curved ink line with both corners clearly UP, cheeks lifted a little; eyes OPEN, looking to the picture right and up at his father, lower lids pushed up a little; the inner ends of the brows stay raised and a little together. Dry eyes, not crying.")
PP="an Indian mother (left, partly behind a boy's black hair) and an Indian father with glasses and moustache (right) on a sofa, laughing warmly at each other, soft background figures"
j('g3_T1','c03bg',PP,"Change ONLY the two mouths. Father: he is speaking warmly, mouth a little open under the moustache, half as tall as now, a hint of upper teeth. Mother: lips closed in a soft listening smile. Eyes, brows, hair, hands, cup untouched.")
j('g3_T2','c03bg',PP,"Change ONLY the two mouths. Father: lips closed in a warm smile under the moustache, one curved line. Mother: a smile with lips a little parted, a thin strip of upper teeth. Eyes, brows, hair, hands, cup untouched.")
j('g3_L2','c03bg',PP,"The second drawing of the same laugh. Change ONLY mouths and eyes: both mouths still laughing but about half as open as now, corners up, upper teeth; both have their eyes narrowed softly by the laugh, lower lids pushed up, still open. Brows, hair, hands, cup untouched.")
j('w3','c03w',"a mother's two hands holding a steel-rimmed cream cup in her lap, green saree","Change ONLY the bangles: exactly TWO thin plain gold bangles on each wrist instead of four, plain skin of the wrist where the others were. Fingers, cup and saree untouched.")
j('b3_D3','c03',B3,U+"Between two beats of a small put-on laugh: mouth half open, a narrow smiling opening with a strip of upper teeth, both corners clearly UP, cheeks lifted with a small smile line; eyes OPEN, looking to the picture right and up at his father, lower lids pushed up a little; the inner ends of the brows stay raised and a little together. Dry eyes, not crying.")
json.dump({'jobs':J},open('jobs-1.json','w'),indent=1); print(len(J))
