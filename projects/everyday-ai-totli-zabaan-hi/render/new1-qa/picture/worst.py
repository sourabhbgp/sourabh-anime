import subprocess
from PIL import Image, ImageDraw, ImageFont
F="/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/render/film-NEW1.mp4"
font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",22)
def fr(n):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{n/30:.4f}","-i",F,"-frames:v","1","/tmp/_w.png"]); return Image.open("/tmp/_w.png").convert("RGB")
def sheet(out,items,H=640):
    ims=[]
    for n,lab,box,safe in items:
        im=fr(n)
        if safe:
            d=ImageDraw.Draw(im,"RGBA"); d.rectangle([0,1500,1080,1920],fill=(255,0,0,90)); d.rectangle([940,900,1080,1500],fill=(255,0,0,90))
        if box: im=im.crop(box)
        im=im.resize((round(im.width*H/im.height),H)); ims.append((im,f"{n/30:.2f}s {lab}"))
    W=sum(i.width for i,_ in ims)+10*len(ims); S=Image.new("RGB",(W,H+34),(15,15,15)); d=ImageDraw.Draw(S); x=0
    for im,l in ims: S.paste(im,(x,34)); d.text((x+4,6),l,fill=(255,255,0),font=font); x+=im.width+10
    S.save(out,quality=88); print(out,S.size)
sheet("worst-1-stroke-side.jpg",[(1000,"S4 master: RIGHT arm curled (near)",(0,500,800,1300),0),(1100,"S4 LOOK: near=RIGHT arm reaches, LEFT curled",(0,650,800,1450),0),(600,"S1 F: button in RIGHT hand",(0,1100,1080,1920),1),(690,"S1 Q: button in LEFT hand",(0,700,1080,1500),0)])
sheet("worst-2-props.jpg",[(1290,"PLUG dangling",None,1),(1990,"END-WIDE on blanket",None,0),(3090,"S7 no tray",None,0),(3165,"S7 dangling",None,0)])
sheet("worst-3-dissolves-door.jpg",[(1590,"swallow->cry face over face",None,0),(1952,"cry face over END-WIDE",None,0),(1000,"master: table on her LEFT",None,0),(1200,"doorway: table on her RIGHT (flip)",None,0)])
sheet("worst-4-morning-set.jpg",[(3360,"night lamp",None,0),(3705,"morning no lamp",None,0),(4080,"end 2 tables",None,0),(1880,"tears",(100,250,900,1250),0)])
