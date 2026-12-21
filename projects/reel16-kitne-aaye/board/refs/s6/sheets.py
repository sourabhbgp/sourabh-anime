import sys
from PIL import Image
r='board/refs/s6/'; W,H,G=3344,1882,14; WHITE=(250,249,247)
op=lambda n:Image.open(r+n+'.png').convert('RGB')
def skin(im,src,dst):
    k=[b/a for a,b in zip(src,dst)]; out=[]
    for p in im.getdata():
        R,g,b=p; w=min(1,max(0,(R-g-25)/25))*min(1,max(0,(R-165)/30))
        out.append(p if w==0 else tuple(min(255,int(c*(1+(q-1)*w)+.5)) for c,q in zip(p,k)))
    o=Image.new('RGB',im.size); o.putdata(out); return o
def panel(im,w,h,ax=.5,ay=1.):
    p=Image.new('RGB',(w,h),im.getpixel((im.width-6,6))); s=min(w/im.width,h/im.height)
    i=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); p.paste(i,(int((w-i.width)*ax),int((h-i.height)*ay))); return p
def papa():
    T=(252,174,117); B={}
    for n,o,s in (('papa-b-t3','papa-b-F',(252,186,129)),('papa-c-t2','papa-c-F',(252,192,135)),('papa-d-t1','papa-d-F',(252,186,129))):
        B[o]=skin(op(n),s,T); B[o].save(r+o+'.png')
    c=Image.new('RGB',(W,H),WHITE); h1=748; h2=H-3*G-h1; w=(W-5*G)//4
    for k,n in enumerate(('papa-h1-t1','papa-h2-t2','papa-h3-t4','papa-h4-t1')): c.paste(panel(op(n),w,h1),(G+k*(w+G),G))
    a=op('papa-a-t2').crop((236,0,1236,1024)); wa=round(1000*h2/1024); wb=(W-5*G-wa)//3
    c.paste(a.resize((wa,h2),Image.LANCZOS),(G,2*G+h1))
    for k,n in enumerate(('papa-b-F','papa-c-F','papa-d-F')):
        i=B[n]; cw=round(1536*wb/h2); c.paste(i.crop((0,0,min(1024,cw),1536)).resize((round(min(1024,cw)*h2/1536),h2),Image.LANCZOS),(2*G+wa+k*(wb+G),2*G+h1))
    c.save(r+'S6-papa.png')
def mum():
    c=Image.new('RGB',(W,H),WHITE); q=(H-3*G)//2
    for k,n in enumerate(('mummy-m1-t1','mummy-m2-t1')): c.paste(op(n).resize((q,q),Image.LANCZOS),(G,G+k*(q+G)))
    c.paste(panel(op('sis-sleep-t2'),W-3*G-q,H-2*G),(2*G+q,G)); c.save(r+'S6-mummy-sister.png')
def places():
    c=Image.new('RGB',(941*3+4*G,1672+2*G),WHITE)
    for k,n in enumerate(('bed-t2','door-night-t1','door-day-F')): c.paste(op(n).resize((941,1672)),(G+k*(941+G),G))
    c.save(r+'S6-places.png')
{'papa':papa,'mum':mum,'places':places}[sys.argv[1]]()
