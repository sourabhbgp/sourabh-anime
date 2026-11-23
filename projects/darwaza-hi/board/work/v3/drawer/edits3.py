import sys; sys.path.insert(0,'projects/darwaza-hi/board/work/v3/drawer')
from common import *
K="Portrait 9:16 vertical frame. EDIT image 1 IN PLACE: the same camera, framing, room and every object pixel-identical; only the change listed. "
jobs=[
 dict(id="S3-B1",aspect="9:16",resume=CH["S3B1"],refs=[f"{F}/S3-A3b.png",f"{F}/S0-hall-doorcorner.png"],out=f"{F}/S3-B1.png",note="v3 S3-B1: light edit of S3-A3b to the afternoon.",
  prompt=K+"Image 2 = the same corner in daylight-to-dusk colours (for the wall and door colours only; its chappals are NOT added back). "+N["S3-B1"]+" Nobody in the frame. No text."),
 dict(id="S3-07j",aspect="9:16",resume=CH["HK"],refs=[f"{F}/S3-07g.png",HURT,OLD],out=f"{F}/S3-07j.png",note="v3 S3-07j: night, the lump swollen with a dried line, the lens cracked.",
  prompt=K+"Image 2 = her sheet after the fall (view 5 at the far right is the wound on the first night). Image 3 = her face before. "+N["S3-07j"]+" No text."),
]
dump(jobs,"jobs-e3.json")
