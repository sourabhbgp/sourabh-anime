"""Build anim/music/index.html: the playable, analysed music list for Thoda Waqt.

Data: ../../audio/music-cands-film/analysis-files.json, analysis-previews.json, itunes-previews.json
(made by analyse_film_music.py and the iTunes Search API). The picks and notes below are the audio worker's
reading of those measurements; nobody has listened yet. Run: python3 build_page.py
"""
import html, json, pathlib

HERE = pathlib.Path(__file__).parent
AUD = HERE.parent.parent / "audio" / "music-cands-film"
FILES = {r["file"]: r for r in json.load(open(AUD / "analysis-files.json"))}
PREVA = json.load(open(AUD / "analysis-previews.json"))
PREVS = json.load(open(AUD / "itunes-previews.json"))

IG = "Instagram only (use in Edits)"
FREE = "Free for both (CC BY: credit)"

# (part, kind, ref, title, artist, licence, seek_s, fit, rec, mood, found)
# kind "file": ref = mp3 name; kind "prev": ref = preview index in itunes-previews.json
T = [
 # Part 1: late night
 ("p1", "prev", 12, None, None, IG, 10, 5, "Instagram",
  "solo violin over a soft bed, pleading, held notes",
  "Same violinist and recording sound as the rain theme (Adharsh Arjun), so the nights continue Scene 1 instead of "
  "starting a new world. The sparsest of all Instagram previews (144 note starts a minute); from 0:12 to 0:16 almost "
  "no new notes, only long held ones. Key D minor (estimate). Heavy soft low bed (76% of energy under 250 Hz): high-pass "
  "it under the voice message."),
 ("p1", "file", "p1-meditation-from-thais.mp3", "Meditation from Thais (Massenet)", "Bomsori Kim, violin", FREE, 11, 5, "free",
  "aching solo violin, long notes, tender",
  "Soft harp and piano 0:00 to 0:12, the violin enters at 0:13 (the spectrum brightens sharply there) and sings the "
  "first theme quietly to about 0:50. Climax 2:00 to 2:20, quiet bridge 2:24 to 2:35. Key D major (estimate), the "
  "relative major of the theme's B minor: the closest key family of any file here. A real concert violin. The "
  "recording is quiet (-28 LUFS): it needs about +12 dB."),
 ("p1", "prev", 0, None, None, IG + ". In Edits: yes", 0, 3, None,
  "breathy flute, lonely, steady",
  "The preview stays at one full level for all 30 s: no quiet passage to sit under breathing. Key Bb major "
  "(estimate), a half step from the theme's B minor, so never crossfade it straight into the theme. A flute breaks "
  "the violin family."),
 ("p1", "prev", 1, None, None, IG, 0, 3, None,
  "violin and piano, pleading, even",
  "Even level the whole preview, violin and piano balanced. A brighter, different violin tone from the theme's player. "
  "Good tune, but the Adharsh Arjun version of the same song keeps the one player."),
 ("p1", "prev", 16, None, None, IG, 0, 3, None,
  "violin, longing, warm, steady",
  "Same player as the theme. Key A major (estimate), steady, more mid-range than Tum Hi Ho. Warmer than a crying night: "
  "better as a reserve for the healing days."),
 ("p1", "file", "p1-stages-of-grief.mp3", "Stages of Grief", "Kevin MacLeod", FREE, 53, 3, None,
  "slow piano, basses, violin, numb",
  "The sparsest file of all (36 note starts a minute): slow held chords, almost no loudness change (flat within 5 dB). "
  "Bass-heavy (63% under 250 Hz), so it needs a high-pass under any voice. The line brightens at 0:56 (the violin). "
  "Catalogue: \"I'm kind of ok, but still standing out in the rain\"."),
 ("p1", "file", "p1-adrift-among-infinite-stars.mp3", "Adrift Among Infinite Stars", "Scott Buckley", FREE, 4, 3, None,
  "night sky, pads, piano, minimal",
  "Quiet opening 0:00 to about 0:50 (12 to 19 dB under its peak), then a slow build to full at 2:45 to 3:45. A dark "
  "sound (pads and piano); the violin is not clearly the lead in the quiet part."),
 ("p1", "prev", 2, None, None, IG, 0, 2, None,
  "violin with band, busy, live",
  "The busiest preview (266 note starts a minute), heavy low end (80% under 250 Hz) and some rhythm (7% percussive): a "
  "band behind the violin. Not sparse enough for a crying night."),
 ("p1", "file", "p1-midvinter.mp3", "Midvinter", "Scott Buckley", FREE, 4, 2, None,
  "piano lullaby, soft strings, even",
  "One even level from start to the fade at 4:20; piano-led. Pleasant but no violin lead and no quiet passage."),

 # Part 2: healing days
 ("p2", "prev", 5, None, None, IG, 0, 4, "Instagram",
  "piano, then violin, bittersweet, life goes on",
  "The preview opens on soft piano (0:00 to 0:13), then the violin enters at 0:14: the most violin of any preview (9% "
  "of energy above 2 kHz). No beat (2% percussive). The song means \"live today\", the film's point. Key Bb major "
  "(estimate): after the theme, put a fade and room tone between, not a crossfade."),
 ("p2", "file", "p2-simple-duet.mp3", "Simple Duet", "Kevin MacLeod", FREE, 19, 4, "free",
  "piano and violin, slow, quietly hopeful",
  "57 BPM (catalogue), so one bar = 4.2 s for clean cuts. Piano alone 0:00 to 0:18, a short dip, violin enters at "
  "0:21. Later a quiet dip 2:22 to 2:27, a lift 2:28 to 3:00, and a soft final cadence 3:07 to 3:18: one track holds "
  "healing, homecoming and ending. Key C major (estimate). Kevin MacLeod builds with sampled instruments (check by "
  "ear next to the real violin of Thais)."),
 ("p2", "prev", 3, None, None, IG, 0, 4, None,
  "light flute, gentle swells, warm",
  "Same film as Chupke Se (Saathiya). Key B major (estimate): the parallel major of the theme, the brightest true key "
  "match. Gentle swells, no beat. Only minus: a flute, not a violin."),
 ("p2", "prev", 10, None, None, IG, 0, 3, None,
  "violin, steady, bright minor",
  "Same player as the theme. G minor (estimate), steady full level to 0:22, then softer. Kannalane is a wedding song, "
  "so a viewer who knows it may read it as festive."),
 ("p2", "file", "p2-beautiful-oblivion.mp3", "Beautiful Oblivion", "Scott Buckley", FREE, 96, 3, None,
  "cyclic piano, strings, solo violin",
  "Very quiet cyclic opening 0:00 to 0:28 with soft swells about every 14 s; warmer and brighter from 1:40 (likely the "
  "solo violin); loud from 4:30. The cycling suits the Scene 4 time-lapse."),
 ("p2", "file", "p2-growing-up.mp3", "Growing Up", "Scott Buckley", FREE, 4, 3, None,
  "intimate piano, triplets, moving on",
  "Piano only, steady triplets (16 to 18 note starts every 4 s), one level until the fade at 1:32. Days passing "
  "without a big feeling, but piano breaks the violin family."),
 ("p2", "prev", 4, None, None, IG, 0, 3, None,
  "flute, calm, then building",
  "Calm first 20 s, builds to full at 0:22 to 0:30. The brightest preview (centre near 2 kHz). Flute."),
 ("p2", "prev", 11, None, None, IG, 0, 2, None,
  "violin with light rhythm",
  "Same player, but 14% percussive: a light rhythm under it. A gap at 0:20."),
 ("p2", "prev", 15, None, None, IG, 0, 2, None,
  "violin, bright, rhythmic",
  "Same player; 10% percussive and bright. Too busy for dialogue scenes."),

 # Part 3: homecoming
 ("p3", "prev", 13, None, None, IG, 2, 4, "Instagram",
  "warm violin, smiling, Rahman",
  "Same player as the theme, a melody that smiles: the lift without drums (6% percussive, low). The preview starts from "
  "silence and is full by 0:04. Key D minor (estimate). A. R. Rahman like the theme."),
 ("p3", "file", "p2-simple-duet.mp3", "Simple Duet: the lift", "Kevin MacLeod", FREE, 142, 4, "free",
  "piano and violin open up, hopeful",
  "The same Simple Duet file: a quiet dip 2:22 to 2:27, then the fullest section of the piece from 2:28 to 3:00. "
  "Using it here keeps parts 2 to 4 one cue. Cut in on a bar (4.2 s)."),
 ("p3", "file", "p3-amberlight.mp3", "Amberlight", "Scott Buckley", FREE, 104, 4, None,
  "Ghibli warm, piano into orchestra",
  "Soft piano opening; grows into a full orchestral section 1:52 to 3:08 with long held notes (very few note starts: a "
  "warm swell, no beat). From 1:44 the lift lands at about 1:50. Key D major (estimate), the same as Thais."),
 ("p3", "file", "p3-echoes-of-home.mp3", "Echoes Of Home", "Scott Buckley", FREE, 52, 3, None,
  "warm strings, nostalgic, homely",
  "Quiet opening to 0:55, rises 0:56 to 1:00 into a warm full section. Low strings dominate (72% under 250 Hz): it "
  "needs a high-pass under dialogue."),
 ("p3", "file", "p3-reawakening.mp3", "Reawakening", "Kevin MacLeod", FREE, 84, 3, None,
  "piano and cello, easy love theme",
  "Sparse (26 note starts a minute), swells to full at 1:28 and 2:12; catalogue \"useful for quiet talks\". Very quiet "
  "master (-35 LUFS): about +20 dB needed. Cello, not violin."),
 ("p3", "file", "p3-resolutions.mp3", "Resolutions", "Scott Buckley", FREE, 64, 3, None,
  "piano and strings, hopeful build",
  "Quiet opening; a first build 1:04 to 2:20. From 2:56 a dense rhythm (26 note starts every 4 s): use only the first "
  "half."),
 ("p3", "prev", 7, None, None, IG, 0, 3, None,
  "soft piano, homecoming tune",
  "Gentle piano, low and soft, small swells. The Swades homecoming song, but piano only breaks the violin family."),
 ("p3", "prev", 6, None, None, IG, 0, 2, None,
  "unclear from the preview",
  "The preview is very quiet (-29.5 LUFS, 20 dB under the others) and low-heavy with a drop at 0:16: it seems to be "
  "an intro. The main Munbe Vaa line cannot be judged from it. Adharsh Arjun's version is the safer one."),
 ("p3", "prev", 17, None, None, IG, 0, 2, None,
  "violin with a beat",
  "18% percussive: a real beat under it. Breaks the \"no drums\" rule for this film."),
 ("p3", "prev", 8, None, None, IG, 0, 2, None,
  "flute, busy, light",
  "Busy (270 note starts a minute), one flat level. Flute."),

 # Part 4: kitchen ending
 ("p4", "prev", 14, None, None, IG + ". In Edits: yes", 0, 5, "Instagram",
  "the film's own violin returns",
  "The rain theme comes back over the laugh: the same notes now mean \"it got better\". Key B minor (estimate); the "
  "busiest violin line here (ornamented), full level, the phrase ends at 0:28. Scene 1 used source 0:15 to 0:52; Apple "
  "does not say which 30 s the preview is, so pick the passage in Edits (the opening 0:00 to 0:15 is unused)."),
 ("p4", "file", "p2-simple-duet.mp3", "Simple Duet: the ending", "Kevin MacLeod", FREE, 183, 4, "free",
  "settles, resolves, ends",
  "Last phrase from 3:03, final cadence 3:07, fades to silence by 3:18: 15 s, enough for the 9 s scene plus a ring "
  "out. The same cue ends the film, so the free master has only two tracks."),
 ("p4", "file", "p4-salut-d-amour.mp3", "Salut d'amour, Op. 12 (Elgar)", "Emanuel Salvador, violin; Pau Casan, piano",
  FREE, 3, 4, None,
  "tender violin, smiling, love greeting",
  "Piano from 0:03, violin from about 0:07, the first phrase full by 0:09 to 0:13. A quiet, resolved close 2:20 to "
  "2:30. A real concert violin like Thais, so Thais + Salut d'amour would be the most matched free pair. Key E major "
  "(estimate). Quiet live recording (-24 LUFS)."),
 ("p4", "file", "p4-the-long-way-home.mp3", "The Long Way Home", "Scott Buckley", FREE, 148, 3, None,
  "piano lullaby, home, at rest",
  "Piano lullaby, one level to 2:08, then a quieter closing section and the fade at 2:44. Piano only."),
 ("p4", "prev", 9, None, None, IG, 0, 2, None,
  "flute, soft, falling",
  "Key Ab minor (estimate) reads sadder than a smile; the phrase falls away at 0:24."),
]

PARTS = {
 "p1": ("Part 1. Late night alone", "3B voice message, 3E the crying night. About 14 s. Music enters only after he "
        "stops the voice message, and stays out under the crying hold until the sob has been heard dry."),
 "p2": ("Part 2. Passing days, slowly healing", "3A food, 3C and 3D tea stall, 3F, Scene 4 window. About 32 s, under "
        "dialogue: low, warm, no beat."),
 "p3": ("Part 3. Homecoming", "Scenes 5 and 6. About 23 s. Hopeful lift, no drums."),
 "p4": ("Part 4. The kitchen ending", "Scene 7. 9 s under the one narrator line. Tender, resolved, a smile."),
}

SUMMARY = [
 "<b>One voice: the violin.</b> It enters after the voice message, leaves the crying hold dry, and carries the film to the laugh.",
 "<b>Instagram (Edits):</b> Tum Hi Ho Violin (nights), Kal Ho Naa Ho Piano &amp; Violin (healing), Munbe Vaa Violin (homecoming), the Snehithane theme back (kitchen). Three of the four are the theme's own violinist, Adharsh Arjun.",
 "<b>Free master (YouTube, and Instagram if baked in):</b> Meditation from Thais from 0:11 (nights), then Simple Duet as one cue: 0:19 healing, 2:22 lift, 3:03 ending.",
 "<b>Keys (estimates):</b> the theme is B minor; Thais (D major) is its nearest neighbour. Simple Duet (C) and Kal Ho Naa Ho (Bb) are not: fade out, a beat of room tone, then the next, never a crossfade.",
 "<b>My push-back:</b> four tracks in 78 s is the ceiling. If the middle feels like a patchwork, drop Kal Ho Naa Ho and let Munbe Vaa carry parts 2 and 3.",
 "<b>Nobody has listened yet.</b> Every pick is from measurement; your ear decides. Edits was not reachable this session, so \"use in Edits\" titles are unchecked there (two are already known to be in it).",
]


def mmss(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def spark(db, seek, dur, w=320, h=44):
    n = len(db)
    pts = " ".join(f"{i / max(n - 1, 1) * w:.1f},{h - (max(v, -40) + 40) / 40 * (h - 4) - 2:.1f}" for i, v in enumerate(db))
    x = seek / dur * w
    return (f'<svg class="spark" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-label="loudness over time">'
            f'<polyline points="{pts}"/><line x1="{x:.1f}" x2="{x:.1f}" y1="0" y2="{h}"/></svg>')


def card(t, idx):
    part, kind, ref, title, artist, lic, seek, fit, rec, mood, found = t
    if kind == "file":
        a = FILES[ref]
        src = f"audio/{ref}"
        dur = a["dur"]
        length = mmss(dur)
        link = ""
        meas = (f"{length}, {a['lufs']} LUFS, key {a['key']} (est.), {a['perc_share']:.0%} percussive, "
                f"{a['onsets_per_min']} note starts/min, low/mid/high {a['bands']['low<250']:.0%}/"
                f"{a['bands']['mid250-2k']:.0%}/{a['bands']['high>2k']:.0%}")
        btn = f"Play from {mmss(seek)}"
    else:
        p = PREVS[ref]
        a = PREVA[ref]
        assert a["file"] == f"{ref:02d}.wav"
        src = p["previewUrl"]
        title = title or p["trackName"]
        artist = artist or p["artistName"]
        dur = a["dur"]
        length = mmss(p["trackTimeMillis"] / 1000)
        link = f' <a href="{html.escape(p["trackViewUrl"])}" target="_blank" rel="noopener">Apple Music</a>'
        meas = (f"30 s official preview (full song {length}), key {a['key']} (est.), {a['perc_share']:.0%} percussive, "
                f"{a['onsets_per_min']} note starts/min, low/mid/high {a['bands']['low<250']:.0%}/"
                f"{a['bands']['mid250-2k']:.0%}/{a['bands']['high>2k']:.0%}")
        btn = f"Play preview from {mmss(seek)}"
    tag = f'<span class="rec">RECOMMENDED · {rec}</span>' if rec else ""
    dots = "".join('<i class="on"></i>' if i < fit else "<i></i>" for i in range(5))
    licclass = "ig" if kind == "prev" else "free"
    return f"""
<article class="track{' is-rec' if rec else ''}" id="t{idx}">
  <div class="head"><h3>{html.escape(title)}</h3>{tag}</div>
  <div class="meta">{html.escape(artist)} · <span class="lic {licclass}">{html.escape(lic)}</span> · {length}{link}</div>
  <div class="play">
    <button data-a="a{idx}" data-t="{seek}">{btn}</button>
    <span class="fit" title="fit {fit} of 5">{dots} <b>{fit}/5</b></span>
    <span class="now" id="n{idx}"></span>
  </div>
  <audio id="a{idx}" preload="metadata" controls src="{html.escape(src)}"></audio>
  {spark(a['db_1s'], seek, dur)}
  <p class="mood">{html.escape(mood)}</p>
  <p class="found">{html.escape(found)}</p>
  <p class="meas">Measured: {html.escape(meas)}</p>
</article>"""


body = []
idx = 0
for pk, (ptitle, pdesc) in PARTS.items():
    body.append(f'<section><h2>{ptitle}</h2><p class="pdesc">{pdesc}</p><div class="grid">')
    for t in T:
        if t[0] == pk:
            body.append(card(t, idx))
            idx += 1
    body.append("</div></section>")

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Thoda Waqt music</title>
<style>
:root{{--bg:#111;--card:#1b1b1b;--line:#333;--fg:#eee;--dim:#aaa;--acc:#f3c969;--ig:#e58fb0;--free:#8fd3a8;--link:#9cf}}
body{{background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif;max-width:1200px;margin:0 auto;padding:20px 16px 60px}}
h1{{margin:0 0 4px}} h2{{margin:36px 0 2px;border-bottom:1px solid var(--line);padding-bottom:4px}}
a{{color:var(--link)}} .sub{{color:var(--dim);margin:0 0 14px}}
.summary{{background:#1f1a0e;border:1px solid #5a4a20;border-radius:8px;padding:12px 16px}}
.summary ol{{margin:0;padding-left:20px}} .summary li{{margin:4px 0}}
.pdesc{{color:var(--dim);margin:2px 0 12px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:12px}}
.track{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px}}
.track.is-rec{{border:2px solid var(--acc)}}
.head{{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}} .head h3{{margin:0;font-size:17px}}
.rec{{background:var(--acc);color:#111;font-weight:700;font-size:12px;padding:2px 8px;border-radius:10px}}
.meta{{color:var(--dim);font-size:13px;margin:2px 0 8px}}
.lic.ig{{color:var(--ig)}} .lic.free{{color:var(--free)}}
.play{{display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
button{{background:var(--acc);color:#111;border:0;border-radius:6px;padding:7px 12px;font-weight:700;cursor:pointer;font-size:14px}}
.fit i{{display:inline-block;width:9px;height:9px;border-radius:50%;background:#444;margin-right:2px}} .fit i.on{{background:var(--acc)}}
.now{{color:var(--dim);font-variant-numeric:tabular-nums;font-size:13px}}
audio{{width:100%;margin:8px 0 2px;height:32px}}
.spark{{width:100%;height:44px;display:block;background:#151515;border-radius:4px}}
.spark polyline{{fill:none;stroke:#7aa7d9;stroke-width:1.2}} .spark line{{stroke:var(--acc);stroke-width:2}}
.mood{{margin:8px 0 2px;font-style:italic;color:#ddd}} .found{{margin:4px 0}} .meas{{color:var(--dim);font-size:12px;margin:6px 0 0}}
.notes{{color:var(--dim);font-size:13px}}
</style></head><body>
<h1>Thoda Waqt: music, playable</h1>
<p class="sub">Parts 1 to 4 of the film after Scene 2. Each button jumps to the best passage for that part. The strip
under each player is the track's loudness over time (quiet low, full high); the yellow line is where the button starts.
<a href="../music-list.html">The research list</a> · <a href="../index.html">All work</a></p>
<div class="summary"><b>Recommended set</b><ol>{''.join(f'<li>{s}</li>' for s in SUMMARY)}</ol></div>
{''.join(body)}
<h2>Not playable here</h2>
<p class="notes">YouTube Audio Library (needs your YouTube Studio login, YouTube master only): Esther Abrami No.2
Remembering Her, No.7 Alone With My Thoughts, No.6 In My Dreams, No.4 Piano Journey, No.5 The Day I Met Her, No.9
Esther's Waltz; Aakash Gandhi Lifting Dreams. Paid: Hanna Ekstrom Reflections for Solo Violin (Epidemic), The Sunrise
Waltz (Artlist), with you (Musicbed). Free files and credits: <code>audio/music-cands-film/CREDITS.md</code>.
Instagram previews are Apple's official 30 s clips, streamed, not saved. Analysis: <code>analyse_film_music.py</code>
(librosa: loudness per second, key by chroma profile, percussive share, note starts, spectrum bands). Keys and
instruments are estimates from measurement, not from listening.</p>
<script>
const auds=[...document.querySelectorAll('audio')];
auds.forEach(a=>{{a.addEventListener('play',()=>auds.forEach(b=>{{if(b!==a)b.pause()}}));
  a.addEventListener('timeupdate',()=>{{const n=document.getElementById('n'+a.id.slice(1));const s=a.currentTime;
    n.textContent=Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0')}});}});
document.querySelectorAll('button[data-a]').forEach(b=>b.addEventListener('click',()=>{{
  const a=document.getElementById(b.dataset.a);const t=+b.dataset.t;
  const go=()=>{{a.currentTime=t;a.play()}};
  if(a.readyState>=1)go();else{{a.addEventListener('loadedmetadata',go,{{once:true}});a.load()}}
}}));
</script>
</body></html>"""

(HERE / "index.html").write_text(page)
print("wrote", HERE / "index.html", idx, "tracks")
