#!/usr/bin/env python3
"""G1 (night verandah row) shared HyperFrames composite builder, after the S1-06 pilot (video/s1-prod/s1-06).
ONE flat picture group (no parallax: pilot note), one camera (push/pull, optional whole-picture turn), drawn states as
hard swaps on frame numbers, in-place fades of a whole state (time dissolve), overlay kit (steam, glow, moth shadow, dust).
Nothing is warped; only the whole picture group is scaled / turned.
build(here, sid, CFG) writes compositions/<sid>.html, index.html, data.json, hyperframes.json, package.json.
CFG keys: fps, dur, iw, ih, plate, cam{z:[a,b],rot:[a,b],cx:[a,b],cy:[a,b],ease}, tracks[{name,box:[x,y,w,h],imgs:{n:src},sched:[[f,n|None]],breath{from,period,amp}}],
 fades[{src,box,keys:[[f,op],...]}], steam[{x,y,ph,w,h,keys:[[t,op],...]}], glow[x,y,r,op], mshadow[x0,y0,x1,y1,u0,dur,op], dust[x0,y0,x1,y1,n,op]"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
def build(here, sid, CFG):
    FPS,DUR=CFG['fps'],CFG['dur']; IW,IH=CFG['iw'],CFG['ih']; CFG['s0']=1080/IH
    h=['<img src="%s" decoding="sync" alt="" style="left:0;top:0;width:%dpx;height:%dpx"/>'%(CFG['plate'],IW,IH)]
    for i,f in enumerate(CFG.get('fades',[])):
        x,y,w,hh=f['box']; h.append('<img data-fade="%d" src="%s" decoding="sync" alt="" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx;opacity:0"/>'%(i,f['src'],x,y,w,hh))
    if CFG.get('mshadow'): h.append('<div class="mshadow" data-mshadow></div>')
    for i,t in enumerate(CFG.get('tracks',[])):
        x,y,w,hh=t['box']; ims=''; shs=''
        # an image is a src, or [src, dx, dy], or {src, sh, dx, dy}: the WHOLE drawing layer placed dx, dy px off its box (never a part of it).
        # sh = its shadow map (white = none), a multiply layer straight on the picture, under the figure: the master shows through it.
        for n,v in t['imgs'].items():
            v={'src':v} if isinstance(v,str) else ({'src':v[0],'dx':v[1],'dy':v[2]} if isinstance(v,list) else v)
            dx,dy=v.get('dx',0),v.get('dy',0)
            ims+='<img class="st" data-n="%s" src="%s" decoding="sync" alt="" style="left:%dpx;top:%dpx"/>'%(n,v['src'],dx,dy)
            if v.get('sh'): shs+='<img class="shd" data-sh="%d" data-n="%s" src="%s" decoding="sync" alt="" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"/>'%(i,n,v['sh'],x+dx,y+dy,w,hh)
        h.append(shs+'<div class="trk" data-trk="%d" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s</div>'%(i,x,y,w,hh,ims))
    for i,s in enumerate(CFG.get('steam',[])):
        h.append('<div class="steam" data-steam="%d" style="left:%dpx;top:%dpx;width:%dpx;height:%dpx">%s</div>'%(i,s['x']-s['w']/2,s['y']-s['h'],s['w'],s['h'],
            ''.join('<img src="assets/steam-%d.png" decoding="sync" alt=""/>'%k for k in range(4))))
        if s.get('rot'): h[-1]=h[-1].replace('style="','style="transform-origin:50%% 100%%;transform:rotate(%gdeg);'%s['rot'],1)   # the whole steam sprite leaning: its drift direction
    if CFG.get('glow'):
        gx,gy,gr=CFG['glow'][:3]; h.append('<div class="glow" data-glow style="left:%dpx;top:%dpx;width:%dpx;height:%dpx"></div>'%(gx-gr,gy-gr,2*gr,2*gr))
    if CFG.get('dust'): h.append('<div class="dustw" data-dust>%s</div>'%('<i></i>'*CFG['dust'][4]))
    body='<div class="grp" data-g>%s</div>'%'\n'.join(h)
    tpl=open(os.path.join(HERE,'comp.tpl.html')).read()
    comp=tpl.replace('__BODY__',body).replace('__CFG__',json.dumps(CFG)).replace('__DUR__','%.4f'%DUR).replace('__IW__',str(IW)).replace('__IH__',str(IH)).replace('__SID__',sid)
    os.makedirs(os.path.join(here,'compositions'),exist_ok=True)
    open(os.path.join(here,'compositions',sid+'.html'),'w').write(comp)
    open(os.path.join(here,'index.html'),'w').write(open(os.path.join(HERE,'index.tpl.html')).read().replace('__DUR__','%.4f'%DUR).replace('__SID__',sid))
    for f in ('hyperframes.json','package.json'):
        open(os.path.join(here,f),'w').write(open(os.path.join(HERE,'../s1-06',f)).read())
    json.dump(CFG,open(os.path.join(here,'data.json'),'w'),indent=1)
    print('built %s: %.3f s, %d frames'%(sid,DUR,round(DUR*FPS)))
