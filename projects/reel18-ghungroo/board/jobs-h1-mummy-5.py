import json
P='projects/reel18-ghungroo/';F=P+'board/frames/';R=P+'media/h1-mummy/'
D="Edit image 1. Keep the room, lamp table, doorway, door, floor, her head, face, hair, shoulders, sleeves, braid, knees, both feet with every toe, and the shadow exactly as they are, line for line. Change ONLY her two forearms and hands and the lower part of the saree in front of her shins. "
E=" Each hand still holds the YELLOW HEM ITSELF at its two ends, thumb in front, four fingers curled behind, same grip and same hand size, one bangle on each wrist. The arms only straighten a little at the elbows to reach lower; natural forearm length, not stretched. The green cloth in front of the shins simply gets longer and tighter, with the broad yellow border as its lowest edge. Exactly two hands, two feet."
jobs=[
{"id":"Dhalf","refs":[R+"D1full-raw.png"],"out":R+"Dhalf-raw.png","prompt":D+"She has pulled the hem HALFWAY DOWN over the bells: the lowest edge of the yellow border is now at 75 percent of the picture height, so the upper two rows of bells on both ankles are hidden behind the cloth and only the lower two rows are still visible below it."+E},
{"id":"Dcover","refs":[R+"D1full-raw.png"],"out":R+"Dcover-raw.png","prompt":D+"She has pulled the hem ALL THE WAY DOWN: the lowest edge of the yellow border now lies on the top of her feet at about 79.5 percent of the picture height, so NO bell and no cord is visible any more; only her toes and the front of her feet show below the yellow border."+E},
]
json.dump({"board":P+"board","defaults":{"aspect":"9:16"},"jobs":jobs},open(P+'board/jobs-h1-mummy-5.json','w'),indent=1)
