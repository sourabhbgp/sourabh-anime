import json
P = "projects/chhota-sourabh/ep02-barber/final/v11/draw/"
G = (" Keep EVERYTHING else exactly identical and in exactly the same place: his head position, angle and outline, his grey hair, "
     "ears, the moustache shape and size, skin colour and shading, the shirt, towel, arm, the wall, calendar and hooks, the framing "
     "and the clean anime cel line style. Do not redraw, restyle, move, zoom or crop anything else. He never looks at the camera.")
J = {
 "BCU-bliss": "Portrait 9:16 anime frame of a grey-haired barber with a big grey handlebar moustache. Edit this image in place: change ONLY his eyes, eyebrows and the mouth under the moustache: he is blissfully enjoying brushing his own forearm: both eyes fully CLOSED in pleasure (relaxed downward-curved lid lines with lashes), eyebrows relaxed and lifted, no frown at all, a smug little closed-mouth smile under the moustache with the cheeks lifted so the moustache tips rise, his head still tilted down toward picture-left exactly as now. Smug, pampered and very pleased with himself." + G,
 "BCU-puff": "Portrait 9:16 anime frame of a grey-haired barber with a big grey handlebar moustache. Edit this image in place: change ONLY his eyes, eyebrows, cheeks and mouth: he proudly blows on his own forearm: lips pushed out into a small round 'o' under the moustache, both cheeks puffed full of air, eyes closed and pleased (relaxed curved lid lines), eyebrows relaxed and lifted, and three small white curved puff-of-air lines leaving his lips toward the lower left of the picture. Proud and pleased, not angry." + G,
 "BCU-stun": "Portrait 9:16 anime frame of a grey-haired barber with a big grey handlebar moustache. Edit this image in place: change ONLY his eyes, eyebrows and mouth: he has just seen his freshly cleaned forearm covered in hair again: both eyes snapped wide OPEN, small pupils, staring down toward the lower left of the picture at his own forearm, eyebrows raised high and pulled together in stunned annoyance, the moustache tips drooping, mouth slightly open under the moustache in a flat dismayed line. Stunned and annoyed, not angry-shouting, not sad." + G,
}
jobs = [dict(id=k, prompt=v, refs=[P + "out/BCU.png"], out=P + f"out/{k}.png", aspect="9:16") for k, v in J.items()]
json.dump(dict(jobs=jobs), open("jobs-r2.json", "w"), indent=1)
