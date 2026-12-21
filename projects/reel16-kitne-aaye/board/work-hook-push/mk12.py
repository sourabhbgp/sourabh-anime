import json
from PIL import Image, ImageDraw, ImageFilter
B="projects/reel16-kitne-aaye/board/work-hook-push/"
i=Image.open(B+"h2b-c.png").convert("RGB")
m=Image.new('L',i.size,0); d=ImageDraw.Draw(m); d.rectangle((490,560,705,960),fill=255); d.polygon([(700,745),(860,745),(885,830),(850,960),(690,960)],fill=255); d.rectangle((850,480,941,640),fill=255)
j=i.copy(); q=ImageDraw.Draw(j); q.rectangle((500,560,720,960),fill=(243,170,140)); q.rectangle((850,480,941,640),fill=(47,42,115))
i=Image.composite(j.filter(ImageFilter.GaussianBlur(22)),i,m.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(i)
Y=(250,220,130);Y2=(236,205,115);K=(250,184,141);O=(15,10,10)
def limb(p,w,c): d.line(p,fill=O,width=w+8,joint='curve'); d.line(p,fill=c,width=w,joint='curve')
limb([(735,930),(600,985)],24,(60,48,52))                                   # plait, low, behind
limb([(842,832),(893,775),(888,700)],46,Y2); d.ellipse((860,630,925,700),fill=K,outline=O,width=4); d.ellipse((868,540,930,602),fill=(205,212,92),outline=O,width=4)
d.polygon([(735,815),(850,795),(868,850),(800,1080),(660,1050)],fill=Y,outline=O)
limb([(722,868),(640,905),(560,868)],44,Y); d.ellipse((492,828,560,892),fill=K,outline=O,width=4)
limb([(490,800),(680,868)],56,(240,170,125)); d.ellipse((662,838,738,935),fill=(240,170,125),outline=O,width=4)
i.save(B+"layout-2b2.png")
x=[q for q in json.load(open(B+"j10.json"))["jobs"] if q["id"]=="r3-2b-a"][0]; p=x["prompt"]
a=p.index("Image 1 is")
p=p[:a]+"Image 1 is a nearly finished version of this picture with a rough LAYOUT painted over the wrong parts: keep its framing, slight tilt, room, his leaning body, his face and hair, the crooked chair, his right hand on the desk, the plate tipping off the corner with its food, her face, her head, her legs and both feet. The plain blocks (her trunk, her two arms, his forearm and hand, the plait, the ball) only show PLACES: draw them new and finished, as written here. Image 2 is his true face. Image 3 shows his face when he loses control (leave out the sweat drops). Image 4 is her character sheet (ignore the bat). "+p[p.index("ROOM at night"):]
s=p.index("HIS LEFT ARM is completely STRAIGHT"); t=p.index("HIS FACE is turned")
p=p[:s]+"HIS LEFT ARM is completely STRAIGHT, stretched to picture right and slightly down, elbow locked, his shoulder pushed up to his chin. At its end the open PALM is planted on the OUTSIDE of HER RIGHT UPPER ARM, the arm at picture left, just BELOW the round of the shoulder. We see the BACK of his hand: four fingers together pointing up and to picture right, ending on the outer sleeve below the shoulder seam, the thumb at the picture right side of the hand. The hand is small enough to lie on her upper arm only. VERY IMPORTANT: a wide stretch of plain yellow cloth, as wide as his whole hand, stays free between his fingertips and her collar; her neck, throat, chin and the front of her chest are completely free, nothing touches them or covers them. The sleeve is pressed in and creased in deep folds under his palm. "+p[t:]
s=p.index("both arms fly forward and up"); t=p.index("the knee of one leg is up")
p=p[:s]+"HER RIGHT ARM, the pushed one, goes on from under his palm: elbow bent, forearm flung forward to picture left below his arm, hand open and empty, fingers spread, four fingers and one thumb on top. HER LEFT ARM, at picture right, is flung up and out on the other side of her head, a full yellow sleeve from the shoulder to the wrist, the hand open, palm up, four fingers and one thumb, just letting go of the ball. The plait swings low behind her back and comes out at picture left under her arm, one yellow bow, one loose end; it does not cross her throat. She has exactly two arms, each joined to its own shoulder; "+p[t:]
p=p.replace("flies out of her hand at the upper right, whole","flies up from her LEFT hand at the upper right, whole, inside the picture")
json.dump({"defaults":{"aspect":"9:16"},"jobs":[{"id":"r3-2b-"+c,"prompt":p,"refs":[B+"layout-2b2.png"]+x["refs"][1:],"out":B+f"h2b-{c}.png"} for c in "xyz"]},open(B+"j12.json","w"),indent=1)
