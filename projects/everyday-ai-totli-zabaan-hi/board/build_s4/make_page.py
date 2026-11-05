# Builds out/s4-storyboard-versions.html from the three cuts in chatgpt/s4-story/review-director.md, with QA fixes per shot.
import html
P="../chatgpt/s4-story/cells/"
PEAK=[("A12","breaks, first tear"),("A13","strain"),("B24","the word"),("B26","stops"),("B27","tiny smile, one side")]
peakfix="ONE head for all states; only eyes, brows and mouth change. A14's smile is too big, so B27's size. The word has no real panel: B24 is nearest, mouth must stay open through \"ta\". Age 46, tear thin."
PEAK=[("A12","breaks"),("A13","bai.. bai.."),("B24","Be...ta"),("B26","stops"),("B27","tiny smile")]
V=[("Version 1, revised","Your notes in: her face changes through the first half (ChatGPT chose the no-water face, you picked it), a little closer on her, top view of the glass, new ending. Peak audio locked at 8.2 s.",49.1,[
(["C01"],"Night. Medicine time. Nobody has come.","",2.4,"Same room as Scene 2's last wide, dark hall."),
(["C02"],"Tired and calm. She sees the tray.","",2.2,"Chair back, jug on its raised box. Tray and button 10% left, clear of Instagram's icons."),
(["B03","N1"],"The tablet in the bowl. Then the glass from above: dry.","",2.8,"N1 is nearly a top view and reads empty; go straight down in the redraw. The bowl in N1 has lost its tablet: put it back."),
(["F2"],"No water. No shock: a quiet, hurt \"again?\". She takes it in.","",2.0,"Your pick from ChatGPT's four. Redraw at full 9:16 height."),
(["A04"],"She presses. Click. Nothing.","",2.2,"Near arm stays curled, far arm presses. Slightly closer than A04."),
(["N3"],"Harder. Nothing. She is confused, she doesn't know why.","",2.4,"Face is right, ARM IS WRONG: the near dead arm presses here. Redraw with the near arm curled and the far arm pressing, as A04."),
(["C06"],"Her eyes go down the cord. The plug is out.","",2.8,"Remove the charger: empty socket, plug clearly out."),
(["N4"],"She understands. Nobody can hear her.","",2.2,"NEW beat. Good frame, hand curled correctly."),
(["C07"],"She tries to move. Fist, jaw, breath. Nothing.","",2.4,"Keep the grip. Button back on the blanket, chair back."),
(["N5"],"Feet: she pushes, nothing moves.","",1.8,"Fourth try and still no feet can be read: only blanket lumps. I would cut this shot. Your call."),
(["C08"],"She calls to the door. Silence, held on this same frame.","Be.. be..",4.2,"Lamp, table and tray are missing: rebuild the set around it."),
(["C09"],"Her hand picks the tablet out of the bowl.","",1.8,"Far arm stated in words. Bowl where it was in shot 3."),
(["C10"],"She swallows it dry, empty glass in frame.","",2.8,"Face reads 55 plus, redraw at 46. Throat works in two poses. Face still dry."),
([p for p,_ in PEAK],"She breaks, then fights for it. It comes out. She stops. Tiny smile. One slow push all the way.","Be.. be.. bai.. bai.. / Be...ta (take 1)",13.7,"One head for all states. A14's smile is too big, so B27's size. No panel draws the word: the mouth set follows take 1's stutter."),
(["N6"],"Much later that night. Far dimmer, lamp like a night bulb. She has not slept: head turned to the dark door, eyes open.","",3.4,"Very close to what you asked. Bowl is back on the plate: move it to the tray, empty. Slow fade into it so the dimming reads as time passing."),
])]
e=html.escape
def imgs(ids,cls=""):
    return "".join(f'<figure class="{cls}"><img src="{P}{i}.png" loading=lazy><figcaption>{i}</figcaption></figure>' for i in ids)
o=['''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Scene 4 storyboard</title><style>
:root{--bg:#f2f3f5;--fg:#1c1f26;--mut:#5b6170;--card:#fff;--rule:#d6d9df;--acc:#b07800}
@media (prefers-color-scheme:dark){:root{--bg:#14161b;--fg:#e7e9ee;--mut:#9aa1af;--card:#1d2027;--rule:#2d313a;--acc:#f0b429}}
body{background:var(--bg);color:var(--fg);font:17px/1.5 system-ui,sans-serif;margin:0;padding:24px 16px}main{max-width:1500px;margin:auto}
nav{position:sticky;top:0;background:var(--bg);padding:8px 0;z-index:2}nav a{margin-right:18px;color:var(--acc);font-weight:700}
h2{margin:40px 0 4px}.idea{color:var(--mut);margin:0 0 12px}
.strip{display:flex;gap:4px;overflow-x:auto;padding-bottom:8px;margin-bottom:18px}.strip figure{flex:none;margin:0}.strip img{height:190px;display:block}.strip figcaption{font-size:12px;color:var(--mut)}
.new{flex:none;width:107px;height:190px;border:2px dashed var(--acc);border-radius:6px;display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--acc)}
article{display:flex;gap:20px;flex-wrap:wrap;background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:14px;margin-bottom:14px}
.pics{display:flex;gap:8px;flex-wrap:wrap}.pics figure{margin:0}.pics img{height:460px;max-width:100%;display:block;border-radius:6px}.pics figcaption{font-size:13px;color:var(--mut)}
.box{width:258px;height:460px;border:2px dashed var(--acc);border-radius:6px;display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--acc)}
.txt{flex:1 1 300px}.n{font-weight:800;font-size:20px}.line{font-weight:700;color:var(--acc)}.fix{color:var(--mut);font-size:15px}
</style><main><h1>Scene 4 storyboard: Version 1, revised</h1><p class=idea>Pictures are ChatGPT's rough board frames, used for the idea and flow only. Every frame is redrawn at full size. "Fix" is what QA found. Times are planned, nothing is heard yet. Socket frame still shows the charger; it goes in the redraw.</p><nav>''']
for i,v in enumerate(V): o.append(f'<a href="#v{i+1}">{e(v[0].split(":")[0])}</a>')
o.append('</nav>')
for i,(name,idea,sec,shots) in enumerate(V):
    assert abs(sum(s[3] for s in shots)-sec)<0.05,(name,sum(s[3] for s in shots))
    o.append(f'<h2 id=v{i+1}>{e(name)}</h2><p class=idea>{e(idea)} {len(shots)} shots, {sec} s.</p><div class=strip>')
    for s in shots:
        o.append(imgs(s[0]) if s[0] else '<div class=new>NEW</div>')
    o.append('</div>')
    for n,(ids,what,line,t,fix) in enumerate(shots,1):
        o.append('<article><div class=pics>'+(imgs(ids) if ids else '<div class=box>NEW frame</div>')+'</div><div class=txt>'
          f'<div class=n>{n}. {t} s</div><p>{e(what)}</p>'+(f'<p class=line>{e(line)}</p>' if line else '')+f'<p class=fix>Fix: {e(fix)}</p></div></article>')
open("out/s4-storyboard-versions.html","w").write("\n".join(o))
