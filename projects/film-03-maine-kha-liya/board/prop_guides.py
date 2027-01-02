"""Rough proportion guides: Tuni with a smaller head, Kaka narrower with a smaller head."""
from PIL import Image
B="projects/film-03-maine-kha-liya/board/src/"
def head(im,src,out,box,k,chin,cx):  # cut head box from src, paste scaled with its bottom at chin, centred on cx
    h=src.crop(box); h=h.resize((round(h.width*k),round(h.height*k)),Image.LANCZOS); im.paste(h,(round(cx-h.width/2),chin-h.height))
s=Image.open(B+"r2a/S0-tuni.png").convert("RGB"); im=s.copy(); bg=s.getpixel((460,500))
im.paste(bg,(60,0,840,338))
head(im,s,im,(95,25,415,340),.72,346,258); head(im,s,im,(500,25,805,335),.72,344,668); im.save(B+"guide-tuni.png")
s=Image.open(B+"r2a/S0-kaka.png").convert("RGB"); bg=s.getpixel((450,500)); im=s.copy(); im.paste(bg,(0,0,900,941))
for (x0,x1,hx0,hx1,hy) in [(120,405,190,345,158),(535,815,630,765,158)]:
    f=s.crop((x0,150,x1,925)); f=f.resize((round(f.width*.84),f.height),Image.LANCZOS); im.paste(f,(x0+20,150))
    h=s.crop((hx0,15,hx1,hy)); h=h.resize((round(h.width*.8),round(h.height*.8)),Image.LANCZOS); im.paste(h,(round(x0+20+((hx0+hx1)/2-x0)*.84-h.width/2),hy+2-h.height))
im.save(B+"guide-kaka.png")
