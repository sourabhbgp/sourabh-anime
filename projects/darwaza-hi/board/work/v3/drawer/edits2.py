import sys; sys.path.insert(0,'projects/darwaza-hi/board/work/v3/drawer')
from common import *
K="Portrait 9:16 vertical frame. EDIT image 1 IN PLACE: the same camera, framing, room, light and colours, the same woman with the same face, age, hair and clothes; everything outside the change stays pixel-identical. "
jobs=[
 dict(id="S3-A3b",aspect="9:16",resume=CH["S3A"],refs=[f"{F}/S0-hall-doorcorner.png",f"{F}/S3-A3a.png"],out=f"{F}/S3-A3b.png",note="v3 S3-A3b fix: night edit of the door-corner plate, door shut, nobody, the box on its exact spot, scrape mark.",
  prompt="Portrait 9:16 vertical frame. EDIT image 1 IN PLACE (the approved door corner): keep its camera, door (SHUT), frame, chime box, wall, key hook, switch plate, shelf edge, tiles and the brown box EXACTLY where they are. Change ONLY: (1) the light to NIGHT as in image 2: the hall dark blue, only a faint lamp glow from the left behind the camera; the strip under the shut door a THIN cold white street-lamp line, the box hiding its left part; (2) a fresh scrape mark on the dusty tiles from the door sill to the box; (3) REMOVE the pair of rubber chappals by the skirting (she is wearing them). NOBODY in the frame: no person, no foot, no hand. No text."),
 dict(id="S3-03c",aspect="9:16",resume=CH["S3B1"],refs=[f"{F}/S3-03a.png",f"{F}/S3-03b.png",OLD],out=f"{F}/S3-03c.png",note="v3 S3-03c: edit of S3-03a, phone down, combing, the years fall off.",
  prompt=K+"Image 2 is the frame just before (same head). Image 3 = her sheet. "+N["S3-03c"]+OVR+" Five fingers on every hand. No anime marks. No text."),
 dict(id="S3-07g",aspect="9:16",resume=CH["HK"],refs=[f"{F}/S3-07f.png"],out=f"{F}/S3-07g.png",note="v3 S3-07g: edit of S3-07f, fingers at rest, the strip orange.",
  prompt=K+N["S3-07g"]+" Five fingers. No blood. No text."),
]
dump(jobs,"jobs-e2.json")
