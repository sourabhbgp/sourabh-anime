import json,sys
sys.path.insert(0,"video/hook-push/work"); import mk_a as A
O=A.O; t=A.two+"EXACTLY HALF of the way for every line of both people. "
J={"a15":([O+"a1-a.png",O+"a2-a.png"],t+"She is halfway between standing upright and beginning to lean back: hips and chest halfway, pulling elbow half bent, his navy sleeve half as far stretched in her fist. The plait hangs behind her back, only the yellow bow and the loose end show low behind her at hip height. Her mouth is a small open smile. The ball stays in her raised other hand. Both feet flat at the same places. His eyes stay down on the book, mouth shut."+A.end),
"a25":([A.P+"f1-a.png",O+"a3-b.png"],t+"She leans back halfway between the two images, pulling arm straight, back knee half as much bent as in image 2, the plait half as high. The ball stays in her raised other hand. Laughing face. Both feet at the same places. His head and shoulder are tipped half as far toward her as in image 2, eyes down on the book, mouth shut."+A.end)}
json.dump({"defaults":{"aspect":"9:16"},"jobs":[dict(id="an-"+k+"-a",prompt=p,refs=r,out=f"{O}{k}-a.png") for k,(r,p) in J.items()]},open("board/work-hook-push/anim/je.json","w"),indent=1)
