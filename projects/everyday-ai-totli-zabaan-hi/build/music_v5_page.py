#!/usr/bin/env python3
"""Music v5 audition page: render/music-v5/listen.html (11 candidates for the Scene 1 > 2 > 4 arc, round 2).
Data below; clip times from render/music-v5/clips/sections-used.json. Run: python3 build/music_v5_page.py"""
import json, os, html

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = f"{P}/render/music-v5"
SEC = json.load(open(f"{R}/clips/sections-used.json"))
KM = 'Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0)'
def km(t): return f'Music: "{t}" by Kevin MacLeod (incompetech.com). {KM}'
def sb(t): return f'Music: "{t}" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au'

# sim = CLAP sound likeness to Sad Trio + Touching Moments Two minus In This Moment + Wounded (refs: Sad Trio +0.12,
# Touching Moments Two +0.27, In This Moment -0.23, Wounded -0.17). pain = CLAP z for "deeply sad mournful music, sorrow and pain".
C = [
 dict(id="hiraeth", grp="A", rec="NEW TOP PICK", full="sb-hiraeth", title="Hiraeth", by="Scott Buckley", lic="CC BY 4.0", link="https://www.scottbuckley.com.au/library/hiraeth/",
      key="C minor", length="5:46", roles=["build", "more build", "peak"], sim=-0.10, pain=1.45, lift="+1 dB (opens in feeling, not volume)",
      top="Why its peak fits a quiet cry: at 1:52 a lone cello rises over hushed strings, barely louder than the opening, and there are no drums, brass or percussion anywhere in the track. The feeling opens; the volume does not.",
      why="A yearning solo cello over soft strings and pads. Buckley: Hiraeth means \"a longing for a home you can't return to\". One piece carries all three scenes: the opening for Scenes 1 and 2 (ridden low under his lines), the cello's rise at 1:52 for her cry in Scene 4.",
      risk="Same composer as In This Moment. It is full from 0:10, so the build in Scene 1 comes from our ride. Its later climax (4:25) is fuller: not used.",
      credit=sb("Hiraeth")),
 dict(id="string-impromptu", grp="A", rec="SECOND PICK", full="km-string-impromptu-number-1", title="String Impromptu Number 1", by="Kevin MacLeod", lic="CC BY 4.0",
      link="https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1300004", key="C minor", length="6:14", roles=["build", "more build", "peak"],
      sim=-0.10, pain=1.08, lift="+6 dB (strings only)",
      why="Strings only: violins, violas, cellos, basses. Kevin: \"soaring and delicate\". Starts near silent, the swell at 1:47 is strings opening up, nothing struck. Same key as Hiraeth and Laura, so any of the three can swap in.",
      risk="A full string section, so less intimate than one cello; the model hears it as more \"dark\" than tender in places.",
      credit=km("String Impromptu Number 1")),
 dict(id="meditation", grp="A", full="wc-massenet-meditation-bomsori-kim", title="Meditation (from Thais)", by="Massenet, Bomsori Kim (violin), live",
      lic="CC BY 3.0 (Wikimedia Commons)", link="https://commons.wikimedia.org/wiki/File:Meditation_from_Thais_-_Bomsori_Kim.opus",
      key="D major", length="4:46", roles=["build", "peak"], sim=0.14, pain=1.09, lift="+6 dB (violin and piano only)",
      why="One solo violin over piano: the closest instrument to a crying voice, and the most intimate peak here (1:53, the violin pleading). Second closest of all to the sound of your 3.2M reel music, almost no romance measured.",
      risk="A famous melody that never stops: under his lines it competes with the words, so it must sit very low. Major key, sweeter than the others.",
      credit="Music: Massenet, \"Meditation\" from Thais, Bomsori Kim (violin), Premiere Performances of Hong Kong (Wikimedia Commons), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0)"),
 dict(id="bach-sarabande", grp="A", new=True, full="jm-dolgunov-bach-cello-suite-2-sarabande", title="Cello Suite No. 2 in D minor, Sarabande", by="J. S. Bach, Ivan Dolgunov (cello) (Jamendo, via Openverse)",
      lic="CC BY 3.0", link="https://www.jamendo.com/track/1545490", key="D minor", length="3:32", roles=["build", "peak"], sim=0.09, pain=1.06, lift="small (one cello)",
      why="One cello alone, slow, in D minor: the barest, most private sound on the page. The build score is among the highest (the model hears it as quiet aching pain), and it sounds closer to your 3.2M reel music than most.",
      risk="A single instrument never swells: the Scene 4 peak is the line climbing, not more sound. Baroque phrasing may feel old-world.",
      credit="Music: J. S. Bach, Cello Suite No. 2, Sarabande, performed by Ivan Dolgunov (jamendo.com), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0)"),
 dict(id="scp-hopes", grp="A", new=True, full="km-scp-x6x-hopes", title="SCP-x6x (Hopes)", by="Kevin MacLeod", lic="CC BY 4.0",
      link="https://incompetech.com/music/royalty-free/index.html?isrc=USUAN2000012", key="D minor", length="3:30", roles=["build", "peak"], sim=0.07, pain=0.70, lift="+4 dB (piano and cello only)",
      why="Piano and one cello, D minor. Kevin: \"haunting music for storytelling, with a cello\". Close to your 3.2M reel by sound; the cello comes forward at about 1:10.",
      risk="Written for spooky stories: may lean haunted rather than tender. Pain score is modest.",
      credit='Music: "SCP-x6x" by Kevin MacLeod (incompetech.com). ' + KM),
 dict(id="immersed", grp="A", full="km-immersed", title="Immersed", by="Kevin MacLeod", lic="CC BY 4.0",
      link="https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1600010", key="unclear (E)", length="4:09", roles=["build", "peak"],
      sim=-0.05, pain=1.46, lift="+1 dB",
      why="Piano and strings, \"minimal and somewhat droney\": thin enough under words. Its softest open moment is about 1:55.",
      risk="Calm more than aching; the peak is a little fuller, not a cry.",
      credit=km("Immersed")),
 dict(id="chopin-nocturne", grp="A", full="wc-chopin-nocturne-c-sharp-minor-musopen", title="Nocturne in C-sharp minor (Op. posth.)",
      by="Chopin, Musopen recording", lic="CC BY 3.0 (Wikimedia Commons)", link="https://commons.wikimedia.org/wiki/File:Chopin,_Nocturne_in_C-sharp_minor,_Op._Posth.ogg",
      key="C# minor", length="4:12", roles=["build", "peak"], sim=0.16, pain=0.23, lift="+4 dB (solo piano)",
      why="Solo piano, slow and broken-hearted. By sound the closest of all to Sad Trio and Touching Moments Two. Its soft peak (1:28) is the piano line opening, no other instrument.",
      risk="The model's pain score is low (it hears \"classical piano\"). A melody all the way, so it must sit low under lines. Well known.",
      credit="Music: Chopin, Nocturne in C-sharp minor (Op. posth.), recording by Musopen (Wikimedia Commons), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0)"),
 dict(id="laura", grp="B", full="jm-lifeless-laura", title="Laura", by="Lifeless (Jamendo, found through Openverse)",
      lic="CC BY 3.0", link="https://www.jamendo.com/track/1355941", key="C minor", length="4:43", roles=["build", "more build"],
      sim=-0.06, pain=1.79, lift="flat",
      why="Bowed strings in C minor, slow and steady: the highest pain score of all. A darker build for Scenes 1 and 2, then Hiraeth's cello (1:52) or String Impromptu (1:47) for Scene 4: same key, same strings, the switch hides in Scene 3.",
      risk="An unknown composer; level is very even, so the build comes from our mix.",
      credit="Music: \"Laura\" by Lifeless (jamendo.com), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0)"),
 dict(id="promising-relationship", grp="B", full="km-promising-relationship", title="Promising Relationship", by="Kevin MacLeod", lic="CC BY 4.0",
      link="https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100104", key="C minor", length="1:48", roles=["build"],
      sim=-0.07, pain=1.05, lift="small",
      why="Very quiet piano and strings in C minor (the softest of all). A build in place of Laura, then Hiraeth for Scene 4.",
      risk="The title is about romance; only 1:48 long.",
      credit=km("Promising Relationship")),
 dict(id="dark-times", grp="C", full="km-dark-times", title="Dark Times", by="Kevin MacLeod", lic="CC BY 4.0",
      link="https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100747", key="A minor", length="3:04", roles=["build"],
      sim=-0.12, pain=1.29, lift="small",
      why="Low strings only, A minor. Kevin: \"deeply troubling and somber\". Build only now (its partner There Was A Time is out).",
      risk="Dark and heavy more than tender: may read as danger, not pity.",
      credit=km("Dark Times")),
 dict(id="colorless-aura", grp="C", full="km-colorless-aura", title="Colorless Aura", by="Kevin MacLeod", lic="CC BY 4.0",
      link="https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1400008", key="D minor", length="2:38", roles=["build"],
      sim=-0.11, pain=1.01, lift="small",
      why="Solo piano in D minor. Kevin: \"Extraordinarily depressing piano solo\". Build only.",
      risk="Processed, electric-piano colour; no peak.",
      credit=km("Colorless Aura")),
]
GONE = [("Tchaikovsky, Pathetique IV (was the top pick)", "its climax is full orchestra with brass and timpani (brass tag 0.72): big hits under a quiet cry"),
        ("There Was A Time (Scott Buckley)", "a percussive pulse (7 to 12 percent of its energy) runs under its whole second half and climax"),
        ("Rumination (Kevin MacLeod)", "the swell at 0:50 brings in brass and full orchestra"),
        ("The Parting (Kevin MacLeod)", "low brass (trombones, horn, tuba) carry its opening up")]
GROUPS = {"A": ("One track carries the whole arc", "A quiet painful stretch for Scenes 1 and 2, and a later part of the SAME piece where the feeling opens for Scene 4: a solo line rising, strings swelling softly. Nothing struck, no brass. Best case: one continuous score."),
          "B": ("Two tracks that join", "A build track for Scenes 1 and 2, then a second track's climax for Scene 4, same key and the same family of instruments. The switch hides in Scene 3."),
          "C": ("Build only", "Strong for Scenes 1 and 2; no explosion of their own.")}
ROLE = {"build": "Scene 1 build", "more build": "Scene 2 more build", "peak": "Scene 4 peak (soft)"}
CLIPNAME = {"build": "Build section (Scenes 1 and 2)", "peak": "Peak section (Scene 4, her cry): the most open, still soft part"}
def mmss(t): return f"{int(t // 60)}:{int(t % 60):02d}"

css = open(f"{P}/music/v3/listen.html").read().split("<style>")[1].split("</style>")[0]
css += ".rec{display:inline-block;background:var(--acc);color:var(--card);border-radius:6px;padding:2px 8px;font-size:.8rem;font-weight:700;margin:0 6px 6px 0}.card.top{border:2px solid var(--acc)}video{width:100%;max-width:360px;display:block;margin:6px 0;border-radius:8px;background:#000}"
o = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Reel 8 Music v5</title><style>{css}</style></head><body><main>',
     '<h1>Reel 8 "Bai...tho": music v5, a pain arc</h1>',
     '<p class="status" id="status">STATUS (round 2): "explosion" now means the feeling opens, not the volume. Pathetique and three others are gone (drums, brass or full orchestra at their climax). New top pick: Hiraeth. 11 tracks, 3 of them new (marked NEW). Every track left was checked for drums, percussion, brass and timpani: none found. Measured, not listened: pick by ear.</p>',
     '<p class="lead">The arc: Scene 1 (36 s) slow build of pain, pity for her, anger at him. Scene 2 (10 s) more build, her helplessness. Scene 4 (night, dead bell, dry swallow, "Be...ta") the explosion: crying, music fully open. The pick replaces "In This Moment" in Scenes 1 and 2 and "Wounded" in Scene 4.</p>',
     '<p class="lead"><b>Scene 4 is not loud.</b> She cries quietly alone; the peak is a solo cello, violin or piano line rising, strings swelling softly, a held clashing note that resolves. No drums, percussion, brass, timpani or big orchestral climax.</p>',
     '<p class="lead">Each card: the whole track, the suggested build section (46 s, for Scenes 1 and 2) and, where it has one, the peak section (about 30 s, for Scene 4: her quiet cry alone in the dim room, so the most emotionally open part that stays soft). Clips are level matched, so compare the feeling, not the volume. "Like your 3.2M reel" is a machine measure of how close the sound is to Sad Trio and Touching Moments Two and how far from In This Moment and Wounded: Sad Trio scores +0.12, Touching Moments Two +0.27, In This Moment -0.23. "Pain" is the model\'s score for "deeply sad, mournful, suffering" (1 is clear, 1.5 and up is strong).</p>']
n = 0
for g in "ABC":
    t, d = GROUPS[g]; o.append(f'<h2 class="sect">{html.escape(t)}</h2><p class="lead">{html.escape(d)}</p>')
    for c in [c for c in C if c["grp"] == g]:
        n += 1
        o.append(f'<div class="card{" top" if c.get("rec") else ""}" id="{c["id"]}"><div class="head"><div class="num">{n}</div><div>')
        if c.get("rec"): o.append(f'<span class="rec">{html.escape(c["rec"])}</span>')
        if c.get("new"): o.append('<span class="rec">NEW</span>')
        o.append(f'<h3>{html.escape(c["title"])}</h3><p class="by">{html.escape(c["by"])} | {html.escape(c["lic"])} | <a href="{c["link"]}">source</a></p></div></div>')
        o.append('<div class="flags">' + "".join(f'<span class="tag">{ROLE[r]}</span>' for r in c["roles"]) + f'<span class="tag">{c["key"]}</span><span class="tag">{c["length"]}</span><span class="tag">quiet to full: {c["lift"]}</span><span class="tag">like your 3.2M reel: {c["sim"]:+.2f}</span><span class="tag">pain {c["pain"]:.2f}</span></div>')
        if c.get("top"): o.append(f'<p><b>{html.escape(c["top"])}</b></p>')
        o.append(f'<p>{html.escape(c["why"])}</p><p class="by"><b>Risk:</b> {html.escape(c["risk"])}</p>')
        for role, (a, b) in SEC[c["id"]].items():
            o.append(f'<div class="sec"><b>{CLIPNAME[role]}</b>, track {mmss(a)} to {mmss(b)}<audio controls preload="none" src="clips/{c["id"]}-{role}.m4a"></audio></div>')
        o.append(f'<div class="sec"><b>Whole track</b><audio controls preload="none" src="full/{c["full"]}.m4a"></audio></div>')
        o.append(f'<dl><dt>Caption credit</dt><dd>{html.escape(c["credit"])}</dd></dl></div>')
o.append('<h2 class="sect">Gone (removed after your note)</h2>')
for t, r in GONE: o.append(f'<div class="card" style="opacity:.6"><h3><s>{html.escape(t)}</s></h3><p class="by">Out: {html.escape(r)}.</p></div>')
o.append('<h2 class="sect" id="underS1">How it sits under Scene 1</h2>')
mixes = os.path.exists(f"{R}/s1-hiraeth.mp4")
if mixes:
    o.append('<p class="lead">The approved Scene 1 picture and sound, only the music changed. Music very low under the first lines, enters about 0.4 s after the pill box hits the floor (15.6 s), ducked under his lines, rising in the gaps. The last video is the current version for comparison. The Pathetique mix is gone.</p>')
    for f, lab, cr in (("s1-hiraeth", "Hiraeth, new top pick (opening)", C[0]["credit"]), ("s1-laura", "Laura (opening)", C[7]["credit"]),
                       ("../s1-redo-R1", "Current: In This Moment", sb("In This Moment"))):
        o.append(f'<div class="card"><h3>{html.escape(lab)}</h3><video controls preload="none" playsinline src="{f}.mp4"></video><p class="by">{html.escape(cr)}</p></div>')
else:
    o.append('<p class="lead">Being built now.</p>')
o.append('<ul class="foot"><li>Measures: CLAP (laion larger_clap_general) on 10 s windows, AST tags (no singing, speech, applause, drums, percussion, brass or timpani in any track left), loudness curves, chroma key. Notes: <code>render/music-v5/NOTES.md</code>.</li>'
         '<li>Dropped in round 1: tracks with voices or choir (At Rest, Heart of Nowhere, What We Don\'t Say), Trio for Piano Violin and Viola (shares its piano part with Long Note Four, used before), flat or romantic ones (Man Down, Bittersweet, When You Are Alone), Albinoni\'s oboe Adagio (gentle, not pain), Nimrod (old recording, licence not clear), Faure Elegie, Rachmaninoff Vocalise and Dvorak "Songs My Mother Taught Me" (CC BY-SA only).</li><li>Round 2, measured and not kept: Water Lily (major, plain), Grave Matters (short, major); Lifeless "Silhouettes" and "Rome" (eerie), Selyanina "Elegy", Dekht "Sadness in Heart" (low pain), Vivari "God is not Digital" (a voice in it), Jalochowski Prelude (bright, flat), MMFFF "Pitch Black Void" (romantic). Most free cello and violin recordings of Faure, Bruch, Bach Arioso and Chopin\'s Cello Sonata on Commons are CC BY-SA, not allowed.</li></ul></main></body></html>')
open(f"{R}/listen.html", "w").write("\n".join(o))
assert "—" not in "\n".join(o) and "–" not in "\n".join(o)
print("ok", n)
