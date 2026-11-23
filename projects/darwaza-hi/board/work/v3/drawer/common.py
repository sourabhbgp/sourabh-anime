import json
B="projects/darwaza-hi/board"; F=f"{B}/frames"; W=f"{B}/work/v3/drawer"
k=json.load(open(f"{B}/konte.json")); N={}
for c in k['cuts']:
  for p in c.get('panels',[]): N.setdefault(p['img'].split('/')[-1][:-4],p['note'])
OLD=f"{F}/S0-mummy-old.png"; HURT=f"{F}/S0-mummy-hurt.png"
CH={"HK":"01a202d6-34ec-7ee2-acb7-b51a89842e71","S3A":"01a202d6-34ec-7211-9a46-cb4293b7a104","S3B1":"01a202d6-34ec-75a2-90a5-6f313bae60b6","S3B2":"01a202d6-34ec-7573-afd5-52c4f2cd8c12"}
OVR=(" IMPORTANT OVERRIDE: she is the TRULY OLD woman of the attached S0-mummy-old sheet: deep forehead lines, crow's feet, deep nasolabial lines, sagging cheeks and jaw, a few age spots, thin lips, dull skin, bony veined hands, no makeup look; never smooth or young.")
T=" Use the sequence sheet you drew in this chat as the staging guide; the written facts win. Five fingers on every hand, every hand joined to its arm. Never mirror. No blood ever. No text anywhere. Nothing important below 80% of the height."
def J(i,sec,refs,roles,extra="",resume=True,note=None):
  d=dict(id=i,aspect="9:16",refs=refs,out=f"{F}/{i}.png",note=note or f"v3 {i}",
    prompt="Portrait 9:16 vertical frame, one single full-quality frame. "+roles+" "+N[i]+" "+extra+OVR+T)
  if resume: d["resume"]=CH[sec]
  return d
def dump(jobs,name): json.dump({"board":B,"jobs":jobs},open(f"{W}/{name}","w"),indent=1)
