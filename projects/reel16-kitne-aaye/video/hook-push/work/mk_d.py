"""Mouths and lids for picture 5 (only that region is used)."""
import json
P="projects/reel16-kitne-aaye/board/work-hook-push/"; O=P+"anim/"
L="Portrait 9:16 vertical frame. 2D TV anime film frame, clean dark ink outlines, flat cel colour. EDIT of image 1: the same close picture of the same little girl, everything pixel for pixel at the same place: head, hair, eyes, brows, nose, cheeks, plait, clothes, floor, light, line weight and colour. Change ONLY "
J={"m-press":"the MOUTH: her lower lip is pushed UP and out a little against the upper lip, the wavy mouth line is a bit shorter and more curved downward, one small dimple line under it: she holds back crying. Mouth shut. No tears running.",
"m-open":"the MOUTH: a small shaky breath in, the lips part by a thin gap in the middle, a small dark opening with soft downturned corners, same width and place as now. No teeth. No tears running.",
"m-wave":"the MOUTH: the same shut downturned trembling mouth at the same place, but the wavy line trembles the other way: where the line had a small hill it now has a small dip, the left corner a touch lower than the right one, lower lip pulled a touch in. No tears running.",
"lids":"the EYES: both upper lids and lashes are lowered to cover the upper third of the eyes, irises at the same place and still looking up at him, the lower lids a little raised and wet. Brows, mouth and everything else the same. No tears running."}
json.dump({"defaults":{"aspect":"9:16"},"jobs":[dict(id="an-5-"+k,prompt=L+v,refs=[P+"f5-final-r2.png"],out=f"{O}5-{k}.png") for k,v in J.items()]},open("board/work-hook-push/anim/jd.json","w"),indent=1)
