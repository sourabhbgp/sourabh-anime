import json
F='projects/reel14-darwaza/board/frames/'; I='projects/reel14-darwaza/art/r12b/in/'; R='projects/reel14-darwaza/art/r12b/raw/'
KEEP=" Keep every other pixel of image 1 identical: same camera, framing, room, light, colours, her face, head, phone, her left hand at the phone with its bangle. Same anime style, same line weight and colours as image 1, do not simplify, do not redraw anything else. No text."
FACE=" Her face stays as image 1, light; no new tears, no red rims, no red under the eyes, no blush."
BR=" Her braid takes the path of the braid in image 2: over her right shoulder down her chest, the dark tie, then the loose tail ending in a tuft; wherever her arm no longer covers it, the braid shows complete as in image 2."
jobs=[]
def J(id,prompt): jobs.append({"id":id,"out":R+id+".png","refs":[I+"S4-03b-br2.png",R+"S4-03b-br.png",F+"S5-01.png"],"prompt":prompt})
J("S4-03b-d1","EDIT image 1. Change ONLY her right arm and hand (picture left, the hand flat on her chest, with the gold bangle): the hand has just lifted off her chest about 60 px and starts to move down, fingers relaxed, the forearm a little lower."+BR+KEEP+FACE)
J("S4-03b-d2","EDIT image 1. Change ONLY her right arm and hand (picture left, with the gold bangle): the hand is halfway down, at her waist, the forearm hanging diagonally, the relaxed hand near the bottom left of the picture; her chest and the saree where the hand was show clearly."+BR+KEEP+FACE)
J("S4-03b-d3","EDIT image 1. Change ONLY her right arm and hand (picture left): the arm hangs down to her lap as in image 3, the hand below the bottom edge of the picture (not visible), only her upper arm and maroon sleeve at her side; her chest, the saree folds and the whole braid show clearly as image 2."+BR+KEEP+FACE)
json.dump({"board":"projects/reel14-darwaza/board","defaults":{"aspect":"9:16"},"jobs":jobs},open('projects/reel14-darwaza/art/r12b/jobs2.json','w'),indent=1)
