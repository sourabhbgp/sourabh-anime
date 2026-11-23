import sys; sys.path.insert(0,'projects/darwaza-hi/board/work/v3/drawer')
from common import *
K="Portrait 9:16 vertical frame. EDIT image 1 IN PLACE: the same camera, framing, room, light and colours, the same woman with the same face, age, hair and clothes; everything outside the change stays pixel-identical. "
def E(i,sec,a,refs,body):
  return dict(id=i,aspect="9:16",resume=CH[sec],refs=[f"{F}/{a}.png"]+refs,out=f"{F}/{i}.png",note=f"v3 {i}: edit of {a}",prompt=K+body+" "+OVR+" Five fingers on every hand. No blood ever. No anime marks. No text.")
jobs=[
 E("H-00b","HK","H-00a",[OLD],N["H-00b"]),
 E("H-06b","HK","H-06a",[OLD],N["H-06b"]),
 E("S3-A1b","S3A","S3-A1a",[],N["S3-A1b"]),
 E("S3-A2b","S3A","S3-A2a",[],N["S3-A2b"]),
 E("S3-A2c","S3A","S3-A2a",[],N["S3-A2c"]),
 E("S3-A3b","S3A","S3-A3a",[f"{F}/S0-hall-doorcorner.png"],"Image 2 = the original plate (the door shut, the box's exact spot). "+N["S3-A3b"]),
 E("S3-03b","S3B1","S3-03a",[OLD],N["S3-03b"]),
 E("S3-04b","S3B2","S3-04a",[],N["S3-04b"]),
 E("S3-07f","HK","H-07",[],N["S3-07f"]),
]
dump(jobs,"jobs-e1.json")
