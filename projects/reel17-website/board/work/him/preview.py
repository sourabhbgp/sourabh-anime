"""plays frames.json as the builder will: half-size mp4 with sound. python preview.py [a b sheet.jpg x0 y0 x1 y1 cols scale]"""
import json,sys,subprocess,functools; from PIL import Image
from concurrent.futures import ThreadPoolExecutor
H='projects/reel17-website/board/work/him/'; J=json.load(open(H+'frames.json'))['frames']; plate=Image.open(H+'../plate-room.png').convert('RGBA')
@functools.lru_cache(200)
def im(p): return Image.open(H+p).convert('RGBA')
@functools.lru_cache(60)
def stack(k):
    c=im(k[0][0]).copy() if k[0][1:]==(0,0) else None
    if c is None: c=Image.new('RGBA',(1080,1920)); c.alpha_composite(im(k[0][0]).crop((max(0,-k[0][1]),0,1080,1920)),(max(0,k[0][1]),0))
    for n,x,y in k[1:]: c.alpha_composite(im(n),(x,y))
    return c
def frame(f,size=1.0,room=True):
    j=J[f]; c=stack(tuple((l['file'],l['x'],l['y']) for l in j['layers'])); h=j['him']; s=h['scale']; px,py=h['pivot']; z=j['room_push']; W,Hh=round(1080*size),round(1920*size)
    q=1/(size*z); bg=plate.transform((W,Hh),Image.AFFINE,(q,0,0,0,q,730-730/z),Image.BILINEAR) if room else Image.new('RGBA',(W,Hh),(0,214,60,255))
    q=1/(size*s); hi=c.transform((W,Hh),Image.AFFINE,(q,0,px-(px+h['x'])/s,0,q,py-(py+h['y'])/s),Image.BICUBIC); bg.alpha_composite(hi); return bg.convert('RGB')
def seg(a):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-threads','2','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',H+f'seg{a[0]}.mp4'],stdin=subprocess.PIPE)
    for f in range(*a): p.stdin.write(frame(f,.5).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    if len(sys.argv)>1:
        a,b=int(sys.argv[1]),int(sys.argv[2]); x=[int(v) for v in sys.argv[4:9]]; sc=float(sys.argv[9]); w,h=round((x[2]-x[0])*sc),round((x[3]-x[1])*sc); st=int(sys.argv[10]) if len(sys.argv)>10 else 1; F=list(range(a,b,st)); n=len(F); c=x[4]
        from PIL import ImageDraw
        o=Image.new('RGB',(c*w,-(-n//c)*h)); d=ImageDraw.Draw(o)
        for i,f in enumerate(F): o.paste(frame(f).crop(x[:4]).resize((w,h),3),(i%c*w,i//c*h)); d.text((i%c*w+4,i//c*h+2),str(f),fill='white')
        o.save(sys.argv[3],quality=92); sys.exit()
    from multiprocessing import Pool; import os
    R=[(i,i+171) for i in range(0,684,171)]
    with Pool(4) as P: P.map(seg,R)
    open(H+'segs.txt','w').write(''.join(f"file 'seg{a}.mp4'\n" for a,_ in R))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',H+'segs.txt','-i','projects/reel17-website/audio/reel17-audio-r2.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k',H+'preview-r3.mp4'],check=True)
    for a,_ in R: os.remove(H+f'seg{a}.mp4')
    os.remove(H+'segs.txt')
