# Sad beats: music and sound (researched 2026-10-02)

Why: reel four's sad beat (Mummy dressed up, son forgets, she goes to bed, childhood photo,
earrings off, tear) failed partly on sound. The comic bed ("Bumbly March") kept playing with quick
switches, and pops, sparkles, coin sounds, dings and a "soft drip" for the tear stayed in the sad
lines. Companion to `sad-emotion-visuals.md` (pacing, holds, "ma"). Tags: a URL is the source;
[obs] is our own inference. Numbers marked [obs] are starting points to test, not sourced rules.
Several URLs are cited from search summaries, not fetched pages (nofilmschool, sightsoundandstory,
dvxuser, onloopin, cutscore, commercial-acoustics, researchgate, studiobinder). Fetched in full:
Up opening sequence and Reunion (Wikipedia), tabletopcomposer, wevideo, pixflow, scottbuckley,
Wikimedia Commons, incompetech catalog.

## 0. Short answer to "one constant music for sad things?"

No [obs]. One constant bed is the reason the scene read comic: the score must follow the emotion.
But the mood of a sad section should be one held cue, not quick switches. So: comic bed for the
comic part, a beat of silence, ONE sad cue held through the whole sad section (no switching inside
it), then a warm cue (ideally the same theme) for the payoff. Our level was already about right: `scripts/build_mix.py`
(reel constants `SPEECH, PAUSE, EDGE = -15, -12, -9`, music matched to voice +3) puts music roughly
12 to 15 dB under the voice while anyone speaks, inside the sourced gap of about 3 to 15 dB
(section 5). The failure was content (comic track, comic SFX, no drop), not level.

## 1. How film and animation make sadness with sound

| Technique | Finding | Source |
|---|---|---|
| Silence / the drop | "A sudden cut to silence after a chaotic, loud scene can be incredibly jarring and impactful"; in a quiet dramatic moment, removing ambient noise focuses attention on the face or "a single, soft sound, like a tear hitting the floor" | https://www.sightsoundandstory.com/sound-design-secrets-how-audio-shapes-emotion-on-screen/ |
| Silence before entry | A sudden drop to silence in high drama "can be more impactful than a crescendo" and makes the next musical entry stronger | https://www.tabletopcomposer.com/post/how-to-use-silence-in-film-scoring-letting-emotion-breathe |
| When to choose silence | When performance or visuals carry the emotion alone, when dialogue needs room, "to respect serious content", and to contrast with heavily scored scenes around it. "Silence isn't static. It inherits the energy from what came before it" | https://www.tabletopcomposer.com/post/how-to-use-silence-in-film-scoring-letting-emotion-breathe |
| Contrast | "Silence makes the next sound more impactful"; alternate focus between music and sound design rather than playing both at once | https://nofilmschool.com/2011/03/music-silence-5-simple-rules-film |
| Music after the hurt | Some filmmakers put the music after the emotional moment (discussed for The Godfather: the event happens, then the music comes) | https://www.dvxuser.com/threads/when-to-use-music-in-film.332342/ |
| Don't over-signal | Music should shift when the emotion shifts, but not signal every emotion; priming before a payoff works only when used sparingly | https://www.twine.net/blog/film-scoring-tips-creating-emotionally-powerful-soundtracks/ |
| Comic sync kills drama | Mickey Mousing (sound synced to every action) reads as comic "whether this was intentional or not"; it is a pejorative in serious scoring | https://en.wikipedia.org/wiki/Mickey_Mousing , https://tvtropes.org/pmwiki/pmwiki.php/Main/MickeyMousing |
| Removing sound = inner state | Murch removed Pacino's real scream in The Godfather Part II, tension between what we see and expect to hear; Apocalypse Now jungle sounds read as inside Willard's mind | https://transom.org/2005/walter-murch/ , https://www.filmsound.org/murch/stretching.htm |
| Ambience as the scene | Interior ambience gives the room "a personality" that influences the viewer subtly | https://www.indieshortsmag.com/articles/2026/01/sound-design-vs-music-key-roles-in-short-films/ , https://en.wikipedia.org/wiki/Ambience_(sound_recording) |
| "Ma" (Ghibli) | Chihiro's train ride: no words, just the train's hum; covered in full in our visuals doc | https://www.finaldraft.com/blog/hayao-miyazaki-says-ma-is-an-essential-storytelling-tool , `sad-emotion-visuals.md` |
| Musical cues of sadness | Lower pitch, narrow range, slow tempo, minor mode, dull dark timbre, soft level, legato. Mode is the strongest cue, then tempo, register, dynamics | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3726864/ , https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2016.01176/full |
| Emotion reads instantly | 250 ms is enough to tell happy from sad music (Peretz 1998); under 1 s gives an elaborated emotional response (Bigand 2005) | https://nyaspubs.onlinelibrary.wiley.com/doi/10.1196/annals.1360.036 , https://www.researchgate.net/publication/44676361_Judging_familiarity_and_emotion_from_very_brief_musical_excerpts |

What that means for us [obs]:
- The cue does not need to be long to be recognised (under 1 s). It needs to be uninterrupted.
  Every ding, pop or bed switch inside the sad section restarts the viewer's mood.
- The "soft drip" for the tear is Mickey Mousing. A tear gets no sound, or the scene goes almost
  silent so the face carries it.
- Diegetic small sounds are the right SFX: earring placed on a steel or glass dressing table,
  bangles clinking as she lifts her hand, saree rustle, bed creak, switch click for the light,
  ceiling fan hum, wall clock tick. These are real-world and quiet, so they deepen, not joke.
- Subjective dulling: low-pass the ambience (and the comic bed if it tails out) as she withdraws,
  so the world goes muffled and only her small sounds stay clear [obs, common practice; no source
  fetched for a specific cutoff].

## 2. Comedy to sad to comedy without whiplash

| Finding | Source |
|---|---|
| Up, "Married Life": a waltz leitmotif for Ellie (Docter asked for "grandmother's music box"). The music "slows" when they learn they cannot have children. As Ellie nears death "instruments drop out of the harmony, leaving only a piano". The theme returns later, growing as Carl's life turns up | https://en.wikipedia.org/wiki/Up_opening_sequence , https://moviemusicuk.us/2009/05/29/up-michael-giacchino/ , https://sonetlumiereblog.wordpress.com/2018/04/13/film-score-friday-up-2009/ |
| Inside Out, "Bundle of Joy": Riley's theme starts on solo piano, gains guitars, strings, harp; glass bowls stand for Sadness, quietly present across the score | https://www.mfiles.co.uk/reviews/michael-giacchino-inside-out.htm , https://moviemusicuk.us/2015/08/20/inside-out-michael-giacchino/ |
| Google "Reunion" (Ogilvy India, 2013, 3:32): one original song (Clinton Cerejo, vocals Piyush Mishra) carries the whole film; it reads as a single held emotional score, not switching cues [obs] | https://en.wikipedia.org/wiki/Reunion_(advertisement) |
| Hard cut speeds perception, crossfade slows it: "If a hard cut is a statement, a crossfade is a thought." A music transition usually wants a 1 to 2 s crossfade | https://www.capcut.com/create/video-transitions-crossfade-hard-cut-jump-cut |
| Kill energy into a peaceful silence: descend in pitch, thin the texture, fade down; build energy into a tense one | https://www.tabletopcomposer.com/post/how-to-use-silence-in-film-scoring-letting-emotion-breathe |
| Indian emotional ads (Tanishq, Cadbury, Fevicol): no source found on how their music is structured. From watching the genre: one bed per film, usually piano, strings, flute or a soft vocal, with the sad dip carried by thinning, not by changing track [obs] | [obs] |

Our recipe [obs]:
1. Comic to sad: the hurt moment (son forgets) lands on a hard music stop (our `music-drop`),
   then 1 to 2 s of only room ambience (fan, clock). Then the sad cue fades in over about 2 s.
   The stop is the "statement"; the fade-in is the "thought".
2. Inside the sad section: one cue, held. No new music, no comic SFX, no stickers' pop sounds.
3. Sad to warm payoff: crossfade 2 to 3 s into the warm cue, or better, the same theme played
   brighter (the Up and Inside Out move). If the comic bed returns at the very end, come back on a
   hard cut at a joke line, after the warm cue has had at least one full phrase (about 8 s).
4. Leitmotif: give Mummy one theme (a piano or flute melody). Play it lightly in the setup (when
   she dresses up), bare in the sad section, warm at the payoff. The return is what makes viewers
   feel it.

## 3. One constant track or scene-based scoring?

- Score follows emotion: "when the drama or emotion of a scene shifts, so must the music"
  (https://www.twine.net/blog/film-scoring-tips-creating-emotionally-powerful-soundtracks/). A
  comic bed under a hurt mother tells viewers to laugh at her (Mickey Mousing logic,
  https://en.wikipedia.org/wiki/Mickey_Mousing).
- But within one emotional block, hold one cue. Up does not switch tracks inside the sad part; it
  thins the same piece down to solo piano (https://en.wikipedia.org/wiki/Up_opening_sequence).
- Verdict [obs]: scene-based, with few blocks. For a 60 to 80 s reel: comic bed, drop, sad cue,
  warm cue (same theme if possible), maybe a short comic button. Maximum three music blocks plus
  one silence.
- Pipeline gap [obs]: `scripts/build_mix.py` loops ONE track (`DEFAULT_MUSIC` or `--music`) for the
  whole reel with 3 s loop crossfades; the only scene control is `music-drop` (default 1 s). To
  score properly it needs per-scene music cues (track, start, fade-in, fade-out, level), at
  minimum two beds plus silence. A future scene cue like `music: <file> fade=2` would do it.

## 4. Shortlist of free tracks

Verification: Kevin MacLeod data comes from incompetech's own catalog
(https://incompetech.com/music/royalty-free/pieces.json); each MP3 was downloaded from
`incompetech.com/music/royalty-free/mp3-royaltyfree/<title>.mp3` (HTTP 200) and its length checked
with ffprobe. The canonical page is `https://incompetech.com/music/royalty-free/index.html?isrc=<ISRC>`
(the page is JS-rendered, so a fetch shows no text). Licence: CC BY 4.0 with credit
(https://incompetech.com/music/royalty-free/licenses/ , https://en.wikipedia.org/wiki/Kevin_MacLeod).
None of these is a seamless loop: all end on a fade or tail. "Ends silent" means the file fades
to true silence (about -91 dB), so the pipeline's silence trim plus crossfade handles it; "tail"
means it ends on a ringing note (-51 to -64 dB). All are longer than a sad section (10 to 25 s),
so no loop is needed. Moods quote Kevin's own notes.

### (a) Gentle sad / tender mother theme

| Track | Composer | Page (ISRC) | Licence | Length | BPM / mood | End |
|---|---|---|---|---|---|---|
| Touching Moments One - Pulse | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100039` | CC BY 4.0 | 1:42 | free time; solo piano, "classic touching moment", imperfections "to give a more choked up feel". Very quiet file (mean -34 dB) | tail |
| Touching Moments Two - Higher | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100037` | CC BY 4.0 | 2:54 | free time; only the piano's highest register, "can cut through ambient noise and still provide a presence" (good under voice on phones) | ends silent |
| Heartbreaking | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100208` | CC BY 4.0 | 1:36 | 72 BPM; solo piano, "Disappointment from hope" (exactly the birthday beat) | ends silent |
| Memory Lane | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100485` | CC BY 4.0 | 1:51 | 89 BPM, 3/4; quiet piano "for those introspective moments" (photo beat) | tail |
| Lost Time | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1500032` | CC BY 4.0 | 3:47 | 55 BPM; violas, cellos, basses; "will make you cry and not get in the way of those final bits of dialog". Heavier, use only if the beat is very sad | ends silent |
| Nu Flute | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100680` | CC BY 4.0 | 1:23 | 60 BPM; dizi (Chinese flute) with strings, calming/somber/uplifting. Not a bansuri, but closest Eastern flute colour on incompetech | tail |
| Bansuri sample E bass (Bhairav alap) | Prithoo (Wikimedia Commons) | https://commons.wikimedia.org/wiki/File:Bansuri_sample_E_bass.ogg | Public domain | 1:39 (verified 99.3 s) | free time; real solo bass bansuri, raga Bhairav alap: solemn, devotional. The only true bansuri found with a free licence | n/a |

### (b) Bittersweet warm payoff

| Track | Composer | Page | Licence | Length | BPM / mood | End |
|---|---|---|---|---|---|---|
| Reunited | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1200068` | CC BY 4.0 | 1:11 | 120 BPM; piano, strings, light kit; "super-sappy", "really opens up at 38 seconds" (start the cue so 0:38 hits the hug or apology) | tail |
| Simple Duet | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100074` | CC BY 4.0 | 3:19 | 57 BPM; piano and violin, "slower, optimistic and simple" | ends silent |
| Water Droplets on the River | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100427` | CC BY 4.0 | 1:45 | 140 BPM, 6/8; piano, "reminiscent of nice memories from long ago" (childhood photo flashback) | tail |
| Danse Morialta | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1200026` | CC BY 4.0 | 3:56 | 70 BPM; solo piano, tagged "both somber and uplifting": one track that can carry sad AND payoff (leitmotif option) | tail |
| A Kind Of Hope | Scott Buckley | https://www.scottbuckley.com.au/library/a-kind-of-hope/ | CC BY 4.0 | not listed (unverified) | piano, strings, synth; optimism "tinged with a little bit of hesitation" | unverified |
| Wildflowers | Scott Buckley | https://www.scottbuckley.com.au/library/wildflowers/ | CC BY 4.0 | not listed (unverified) | piano and strings, "contemplative, bittersweet", builds to an energetic ending | unverified |

### (c) Light comedy that sits low

| Track | Composer | Page | Licence | Length | BPM / mood | End |
|---|---|---|---|---|---|---|
| Hand Trolley | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100211` | CC BY 4.0 | 1:35 | 105 BPM; solo piano, "lively yet quiet barroom-style ditty" | tail |
| Breaktime | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100302` | CC BY 4.0 | 2:06 | 84 BPM; solo piano, slower version of "Look Busy" | ends silent |
| Hammock Fight | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100213` | CC BY 4.0 | 0:42 | 96 BPM; piano, "light background... possibly for a physical comedy bit". Short: needs looping | ends silent |
| Sneaky | Kevin MacLeod | `https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100750` | CC BY 4.0 | 2:31 | 100 BPM; solo alto flute, mischief, "perfectly suited for a cartoon" (son sneaking, forgetting) | ends silent |

Best pairing for a reel like four [obs]: Hand Trolley (comic, solo piano) then silence then
Heartbreaking (sad, solo piano) then Danse Morialta or Reunited (warm). All piano, so the switch
is a change of mood, not of world. For an Indian colour, the bansuri alap can sit very low under
the photo and earring beat instead of Heartbreaking.

Rejected: Dhaka (sarod, tagged mysterious/mystical, not sad); Vadodora (sitar and bansuri but
"Intense, Grooving"); Pixabay music (own licence, not CC). Already used and excluded: Scheming
Weasel, Cheery Monday, Wallpaper, Pixel Peeker Polka, Easy Lemon, Bumbly March, Gymnopedie No 1,
Hidden Agenda. Feather Waltz and Reawakening are fine too but very quiet files (mean -40 dB);
the pipeline matches loudness, so that only matters for noise.

## 5. Mixing numbers

| Element | Number | Source |
|---|---|---|
| Final master for Reels | about -14 LUFS integrated, true peak at or below -1 dBTP; Instagram turns louder masters down | https://cutscore.io/blog/loudness-for-instagram-reels , https://onloopin.com/blog/lufs-for-instagram-reels |
| Dialogue | -12 to -15 dB (WeVideo); -12 to -10 dB average, peaks near -6 dB (Pixflow) | https://www.wevideo.com/blog/how-to-set-audio-levels , https://pixflow.net/blog/audio-mixing-premiere-pro/ |
| Music under dialogue | -18 to -22 dB (WeVideo), -18 to -25 dB (Pixflow); against their dialogue levels that is roughly 3 to 15 dB under the voice; "if the music feels too loud... lower it further" | same as above |
| Music alone | up to about -10 dB | https://pixflow.net/blog/audio-mixing-premiere-pro/ |
| SFX | -12 to -18 dB, never louder than dialogue unless intentional | https://pixflow.net/blog/audio-mixing-premiere-pro/ |
| Ambience / room tone | no sourced dB found; it is the layer "just beneath the dialogue" | https://www.studiobinder.com/blog/what-is-room-tone/ |
| Bedroom reverb | a typical bedroom has RT60 about 0.3 to 0.5 s; untreated 0.5 to 0.8 s | https://commercial-acoustics.com/guides/reverberation-time-for-different-rooms/ |

Our sad-scene settings [obs, to test]:
- Sad cue under speech: keep our current reel ducking (about 12 to 15 dB under voice); soft piano
  can sit a little higher than a busy comic bed. In the wordless beats (photo, earrings, tear) let
  it rise to about 6 to 9 dB under voice level (the pipeline's 2 s pause rule already lifts it),
  because music carries those moments alone.
- Ambience (fan hum, clock): about 25 to 30 dB under voice, always present in the sad section, so
  the room never goes digitally dead. Bring it up to about 15 dB under in the 1 to 2 s drop.
- Diegetic small SFX (earring on table, bangles): about 10 to 15 dB under voice, dry, short.
- Voice reverb in the quiet room: small-room reverb, decay about 0.4 s, wet low (about 10 to 15%),
  same on every line in that room so it does not jump. Narrator stays dry (he is not in the room).
- Fades: sad cue fade-in 1.5 to 2.5 s; comic bed out on a hard stop at the hurt line (or a 0.3 s
  fade to avoid a click); sad to warm crossfade 2 to 3 s; final fade 2 to 3 s.
- Low-pass on ambience during her withdrawal: sweep down over about 2 s, e.g. to around 2 to 4 kHz
  [obs, no sourced cutoff].

## Rules for our reels

Do:
- Score by emotion block: comic bed, drop, ONE sad cue held, warm payoff. At most three music
  blocks plus one silence.
- Stop the music hard on the hurt line, then 1 to 2 s of room sound only, then fade the sad cue in.
- Let ambience carry the sad section: fan hum, clock tick, distant traffic, low and constant.
- Use real, quiet, diegetic sounds for her actions: earring on the table, bangles, saree rustle,
  light switch.
- Give Mummy a theme (piano or flute) and bring it back warm at the payoff.
- Keep the instrument family the same across blocks (e.g. all piano) so the switch is mood, not
  world.
- Let wordless beats breathe: music a bit higher there, about 6 to 9 dB under voice level.

Don't:
- Don't keep a comic bed under a sad line, even quietly.
- Don't switch music inside the sad section.
- Don't put any comic or UI sound (pop, sparkle, coin, notification ding, whoosh, boing) in the
  sad section, and no sound on stickers there.
- Don't sound the tear. No drip, no sparkle. Silence or near-silence is the sound of a tear.
- Don't bring the music in before the hurt lands; it comes after.
- Don't return to comedy until the warm cue has had one full phrase (about 8 s).
