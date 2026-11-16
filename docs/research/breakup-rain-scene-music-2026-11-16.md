# Breakup in the rain: music, pauses and silence (research for Thoda Waqt Scene 1, 2026-11-16)

Question (Sourabh, after hearing the S1 audio): this scene has been made many times; how do they use background music,
the pauses and the silence? His idea: rain a little lower, music that starts slowly after she delivers her dialogue.
Adds only what `music-for-emotion.md`, `sad-emotion-sound.md`, `emotional-shorts-pacing.md` do not already say.

Source tags: "fetched" = page read; "(search summary)" = only the search result text was seen; "[memory]" = how the
scene plays as we remember it, not confirmed by a source this session, check by watching before quoting it to anyone.
Honest gap: no source gave second-by-second timecodes for these scenes (reviews and fan pages describe them, they do
not time them; YouTube clip captions carry no music tags). The timings in part 2 are ours, against `timing.json`.

## 1. The patterns

1. **The argument plays dry; the score enters after the last cutting word, on the aftermath.** Cast Away has no score
   for most of the island and the first real cue comes at the raft departure, so it "has not been competing all along"
   (Randy Thom, sound-ideas.com, fetched). Tamasha's cafe breakup: Tara pleads, Ved will not stay, and "Agar Tum Saath
   Ho" takes over "in the background" (koimoi.com, fetched); the song then carries the two apart [memory]. The Garden
   of Words: Takao's angry outburst on the stairs, she embraces him, they cry, and the climax "is set to" the theme
   song "Rain" (Wikipedia, fetched; Medium Anitay retrospective, search summary), which runs on into the credits
   [memory]. Chinatown: the love theme enters on the look, not on a line (newenglandfilm.com, search summary).
2. **If music was already playing, the hurt line kills it.** Toradora ep 19: "Lost my pieces" plays and "abruptly
   comes to a stop" at the rejection, as in ep 8 (r/anime rewatch, search summary). Asteroid in Love ep 10: the upbeat
   track stops dead when Ao says she did not make it (TV Tropes "Sudden Soundtrack Stop", search summary). Thai "Unsung
   Hero" pulls its music at 1:48 (`emotional-shorts-pacing.md`). We have no music before her lines, so our "stop" is
   the rain muffle on "Ab mann badal gaya".
3. **The stunned moment belongs to sound design, not to the score.** Aiden Guo: when she is "out of it", slow motion
   and muffled sound, then a fast cut and the sound snaps back (`aiden-guo-ai-anime-2026-11-16.md`, 06:57). Cold
   Mountain: "during the explosion, the music stops entirely", then "reenters as a poignant piano solo" (Berklee Online,
   fetched). Murch removed Pacino's scream in Godfather II (`sad-emotion-sound.md`). The hit or the shock is sound; the
   music comes in after it, small.
4. **Music and ambience take turns.** Thom: "plan deliberate handoffs"; in a lyrical beat "environmental sound recedes
   into filtered, minimal detail" while music fills the midrange; wall-to-wall music "would have flattened the film's
   psychological arc" (sound-ideas.com, fetched). Troy: the drums sit in the gaps of the voice-over and pick up when it
   ends (Berklee, fetched). For us: when music takes the lead, the rain steps down; when sound has the story (her steps,
   the puddle, his knee), music steps back.
5. **The entry is one instrument and it grows by adding, not by jumping.** Cold Mountain's re-entry is solo piano; Up
   thins to piano at the loss (`music-for-emotion.md` s.3). Shinkai's score for The Garden of Words is Kashiwa's piano
   with one violin and one cello (Wikipedia, fetched). K-drama heartbreak ballads "begin in quiet introspection and
   gradually open into full confession before settling back into stillness" (Rolling Stone India, search summary).
6. **The breakup cue does not end with the scene; it carries over the cut into the aftermath.** Tamasha's song over
   the separation [memory]; "Rain" from the stairs into the credits [memory]; 5 Centimeters per Second's closing song
   over the final montage and the train crossing [memory]; Kabir Singh's "Bekhayali" over his descent, "very well
   placed" (indiaforums review, search summary; placement [memory]). The music is the bridge from the hurt to "after".
7. **Counter-example: music everywhere.** Something in the Rain's soundtrack is called "a constant, grating
   interruption" (MyDramaList review, search summary), the drama most often named for the worst OST use (r/kdramas,
   search summary).
8. **Short-form sad edits are song-led from frame one** and the only advice found is "match the music's peaks to key
   moments" (Alight Motion tutorials, search summaries). That is a montage format; our scene is a story whose hook is
   her first line. Do not copy it.

## 2. Spotting sheet for our Scene 1 (seconds from `audio/S1/timing.json`)

**His idea, judged.** Right: no music under any of her lines, and the first music after "Ab mann badal gaya" (ends
22.73) is exactly where Cast Away, Tamasha and The Garden of Words put it. Every spoken line in S1 (hers and his) is
before 22.73, so all dialogue stays dry, and everything after is breath, crying and rain, which music can sit with.
Where the examples differ: (a) 22.8 to 25.4 is the stunned underwater beat and 25.4 is the hard snap back. A cue that
starts "slowly" there fights the muffle and blunts the snap (patterns 3 and 4). (b) Her exit (25.4 to 29.6) is told by
sounds (umbrella moving off, steps, the puddle step); a melody there would score her, not him. So: the seed after
her words, as he wants, but the melody waits until she is gone and he is alone.

| Time (s) | Picture | Music | Rain and the rest |
|---|---|---|---|
| 0 to 22.73 | all five lines | **none** | whole rain about 2 dB lower (`RAIN_REL` -3 to -5); keep every duck under the lines as built |
| 23.4 | muffle complete, his eyes | **seed**: one held low chord (cello or low piano with pedal), fades in over 2 s to about 22 dB under speech; no melody. The only clear sound in the underwater world | muffle as built (low-pass 380 Hz, -12 dB) |
| 25.4 | hard cut, she turns | the chord **holds**, does not snap; it sinks under the rain returning (about 24 dB under speech). No new note on the cut | snap back as built (+2.5 dB burst); this is sound's moment |
| 25.4 to 29.6 | her exit, puddle step 27.55, gone 29.6 | held chord or a second soft chord only, no melody | umbrella moves off right; puddle step stays clear |
| 30.6 (S1-06) to 30.9 | he looks after her, shaky breath | **melody starts**: solo piano, a few slow notes; rises over 3 s to about 16 dB under speech. Starts just after the shaky breath, not on it | bed 2 to 3 dB further down from here and a gentle high cut (Thom: the world recedes); gutter and ground stay as the "place" |
| 33.8 to 35.6 | wide, alone; knees give 35.2; splash 35.6 | **hold the breath**: piano holds one chord, no new notes (the John Lewis pause, `music-for-emotion.md` s.5). Nothing hits the splash | the knee splash and thud are the only events |
| 36.4 (S1-07t) to 41.4 | high wide, then close on him | **cello enters** on 36.4 and grows phrase by phrase (no level jumps), 14 then 12 dB under speech | bed at its lowest (it already drops to -16 at 41) |
| 42.4 to 44 | crying starts | **crest**: the cello's longest note, a held clash that resolves (`music-for-emotion.md` s.4), arriving about 0.5 to 1 s AFTER the first sob so the sob is heard dry first. Peak stays 3 to 4 dB under the cry (about 13 dB under speech) | rain unchanged; the cry on top |
| 44.1 to 46.0 | puddle drop, caught breath | **thin**: cello lets go, piano alone, softer (about 18 dB under speech) | puddle drop clear |
| 46.0 to 47.7 | push in to his bowed head | piano phrase continues | |
| 47.7 to about 53 (S2) | match cut to the bedroom | **carries across the cut** (pattern 6); the piano phrase ends on its own note and rings out (no fader pull mid-phrase) about 4 to 6 s in, before Mummy reaches the door | rain becomes room-muffled rain through the window |
| S2, her line and the 2 to 3 s silence | | out; room and rain only | |
| S2, her hand on his shoulder | | the SAME theme returns, then builds to his second cry | |

Two rules behind the shape: (1) S1's crest is restrained (piano and one cello, no full strings) so S2's breakdown in
Mummy's arms can be the bigger peak: the one big change belongs to the one turn (`music-for-emotion.md` rule 4), and
S2 is where the comfort comes. (2) One cue, one tonic, from 23.4 into S2 (one continuous film-wide mix, 3 s fades).
No sound for the tear (`sad-emotion-sound.md`); the existing band-passed tear drop at -27 dB is close to that line and
should be tested with the music on: if the music is there, drop it.

## 3. What the track must be, and candidates

**Spec.** Solo piano plus one solo cello (a soft low string pad allowed); free tempo or 55 to 65 BPM; minor (D, A or
G minor); no percussion, brass, choir, voice or synth arpeggio; a quiet opening of held chords (8 s or more) before any
melody; one cello phrase with a suspended note that resolves; an ending that thins to piano and rings out unresolved.
Needs about 30 s for S1 (23.4 to 53) plus a return in S2, so a track of 2 min or more. One file for S1 and S2.

None of these is in any posted reel's credit (all `projects/*/publish*.md`, the 50K story, film 02 credits checked).
Already used, so out: In This Moment, Wounded, Sad Trio, Touching Moments Two, Unraveling, Heartwarming, Echoes, Promises
to Keep, Danse Morialta (film 02 v1), Heartbreaking, Memory Lane, Dhaka and the comic tracks. Nobody has heard the
four library tracks in this session; Sourabh picks by ear.

| # | Track | Licence and link | What it is | Fit and risk |
|---|---|---|---|---|
| 1 | **Gemini Lyria take (recommended first)** | made in his Chrome, instrumental only (approved 2026-10-02); our reel eight Lyria takes ran about 2:55 | built to the spec, prompt below | Only option that can have the exact shape (seed, melody, cello crest, piano tail). Make 3 takes, pick by ear, cut on phrase ends |
| 2 | Hiraeth, Scott Buckley | CC BY 4.0, https://www.scottbuckley.com.au/library/hiraeth/ | "calm synth pads, strings and yearning solo cello"; longing for a home you cannot return to (page, fetched) | Cello-led longing fits his collapse; no piano listed, so the 30.6 melody would be cello too. Credit: "'Hiraeth' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au" |
| 3 | Trio for Piano, Cello, and Clarinet, Kevin MacLeod | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100033 | 2:39, 56 BPM, "more contemplative than outright depressing", tempo "highly variable" (incompetech catalogue) | Right instruments; clarinet is a third colour to cut around. Auditioned for reel eight, never posted |
| 4 | Lost Time, Kevin MacLeod | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1500032 | 3:47, 55 BPM, violas, cellos, basses, G minor; "will make you cry and not get in the way of those final bits of dialog" | Best for the 36.4 to 46 crest; no piano, so heavier than our seed. Auditioned for reel eight, never posted |
| 5 | Stages of Grief, Kevin MacLeod | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100408 | 1:48, piano, basses, violin, free tempo; "I'm kind of 'ok', but I'm still standing out in the rain" feel | Mood words match the picture, but it is in a major key ("pretty depressing for being in a major key"): may read too gentle for a breakup. Short for S1 plus S2 |

Credit line for the MacLeod tracks: Music: "<title>" by Kevin MacLeod (incompetech.com), licensed under Creative
Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). Cut and mixed under our voices.

**Lyria prompt (instrumental):**
> Slow, intimate, heartbroken film score for a night scene in the rain, after a girl leaves a young man. Solo felt piano
> and one solo cello, with a very soft low string pad underneath. Free tempo, around 60 BPM, D minor. Shape: it opens
> with 10 seconds of a single quiet held low chord and almost nothing else; then a slow, simple piano melody of a few
> notes with lots of space; after about 35 seconds the cello enters and slowly swells into one long aching phrase whose
> held note clashes and then resolves; then the cello fades away and the piano continues alone, thinning out; it ends
> on an open, unresolved chord that rings out. Restrained, never loud. No drums, no percussion, no brass, no choir, no
> vocals, no synth arpeggios, no big hits. About 2 minutes.
