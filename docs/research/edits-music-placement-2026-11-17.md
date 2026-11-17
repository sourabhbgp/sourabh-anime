# Placing a licensed song precisely in Instagram Edits when the agent cannot hear it

Researched 2026-11-17 by worker "edres" for reel 10 Thoda Waqt (`projects/thoda-waqt-hi/RESEARCH-BRIEF-EDITS-MUSIC.md`).
Read only: Edits and its MCP were not touched. Hard limit kept: no recording of the Mac's sound, no download of either
song or of any preview clip.

Source labels: **[local]** our own worker reports and the app's own data; **[shot]** measured here from the Edits
worker's screenshot `audio/edits-final-timeline.png` (17:11 version); **[web]** public pages; **[inferred]** my reasoning,
not checked by ear.

## The answer in short

1. **Stop looking for "soft" and "strong" passages in the song. There are none worth using.** The violin cover is a
   flat, even master: by the meter it peaks 0.55 to 0.64 everywhere from 0 to 32 s [local], and its timeline outline is
   level within about one pixel in 23 from source 28 to 37 [shot]. Loud and soft must come from clip volume. The Edits
   worker's stacked copies already do that.
2. **What the song does have is a beat and phrases, and Edits gives those as numbers.** `beatMarkers` works on licensed
   songs and flags downbeats [local]. So the job is: volume shape from the cue sheet, phrase position from the beat grid.
3. **One slip per part.** Each silence is a free splice, so Scene 1 has two independent parts (13.5 to 24.5 and 27.5 to
   39.4). Each part gets one anchor: a downbeat on the moment the eye cares about.
4. **Calibrate Edits on our own tone file** (exportable, measurable) to learn its volume law and fade curve. Today both
   are assumed. The screenshot suggests the fade is not linear.
5. **Sourabh's ears are the last gate**, and they can also be turned into data: he drops hand markers on the song in
   Edits while listening, the agent reads their times.

## 1. What Edits shows about a song, and how to use each

| Thing | What it tells a deaf agent | How | Limits |
|---|---|---|---|
| Beat grid, "Beats" tool | Tempo, every beat, downbeats flagged. The only musical structure Edits gives as exact numbers | MCP `beatMarkers` (read), `setBeatDensity`, `addBeatMarker` (hand markers) [local] | Automatic. A downbeat guess can be one beat off. Check: the bar length must be 4 beats and steady |
| Popular segments | Three start times per song (Snehithane violin: 1.5, 16.5, 37.0) [local] | `getMusicTrackDetails`, `listMusicTracks` field `highlights` | Not bar lines: 1.5 to 16.5 is 5.6 bars and 16.5 to 37.0 is 7.6 bars at this tempo [inferred from local numbers]. Treat as "about here, within a second", most likely where creators start the song. Confirm against the downbeats |
| Waveform on the clip | A rough outline, one point per second for a licensed song [local]. It is drawn AFTER the clip's fades: fade in and fade out are visible in it [shot] | Screenshot of the timeline, zoomed in, tall tracks. Reading done here on clip B1: see the table below | Coarse. Values not readable by MCP [local]. Scale (linear or dB) unknown until calibrated |
| Playback meter | Peak level of what is playing. Works on licensed songs [local] | `sampleOutputLevel`, video muted | Windows drift 1 to 2 s [local]. Fix: the one-bar trick in section 4 |
| Sound panel | Volume (silent to +20 dB), fade in, fade out, auto ducking [local] | `setVolume`, `setFade`, `setDucking` | **No volume keyframes**: keyframes are opacity and transform only [local]. Press confirms keyframes "for transitions and other animated changes", nothing on audio [web: CineD]. Ducking is no use: our master has rain or room tone all the way [local] |
| Edit moves | Trim, slip, move, split, duplicate all work on licensed songs; a left trim keeps the source in sync [local] | `trim`, `slipClip`, `move`, `splitClip`, `duplicate` | Speed and pitch are not offered for music [local] |
| Fit to length | Plain cut at the end of the timeline. No remix, no smart trim [local] | `addSongToComposition` | None |
| Loudness, levels, chords | Refuse licensed songs: "no readable source file" [local] | none | Cannot be worked around inside our rule |

Updates checked: beat markers came to Edits in May 2025, keyframes and voice tools in June 2025, the Mac app on
2026-11-05 with waveforms on the timeline and a Beats panel [web]. I found no report of volume keyframes, "sync to beat"
auto-cut for music, or a smart song trim on Mac. One 2026 report says Instagram is testing "sync video effects to music"
in Labs: not released, not for audio shape.

### What the screenshot already shows [shot]

Clip B1 (timeline 27.5 to 39.43, source 28.0 to 39.93, fade in 0.5 s, fade out 3 s), outline height in pixels per half
second, clip 65 px tall, 22.9 px per second:

| Timeline | Source | Height | Reading |
|---|---|---|---|
| 27.5 | 28.0 | 19 | the 0.5 s fade in |
| 28.0 to 35.0 | 28.5 to 35.5 | 21 to 25 | flat: the song itself hardly changes level here |
| 35.5 | 36.0 | 20 | a small dip in the song just before its 37.0 mark |
| 36.0 to 37.5 | 36.5 to 38.0 | 22 to 23 | still full, although the fade out started at 36.43 |
| 37.5 | 38.0 | 15 | |
| 38.0 | 38.5 | 6 | |
| 38.5 | 39.0 | 2 | |

Two findings. (a) The method works: fades and the song's outline can be read from a plain screenshot. (b) The fade out
stays near full for the first third and then falls fast. Either Edits' fade curve is not linear, or the outline is
drawn on a dB-like scale. The Edits worker's gain table assumes linear fades. This needs the calibration in section 4.

## 2. The two songs: public facts

**Snehithane x Chupke Se Violin (Instrumental)**, Adharsh Arjun [web]
- Single, released 2025-11-08, label Hertz Records, distributed by DistroKid. Violin and production: Adharsh V A.
  Songwriter credit: A. R. Rahman. Length 1:04. Shazam lists 89 BPM. Spotify showed about 643,000 plays.
- Edits agrees on tempo: a beat every 0.67 s, a bar every 2.67 s, 95 beats, so about 24 bars in the whole track [local].
- "Chupke Se" (Saathiya) is the Hindi version of "Snehithane" (Alaipayuthey): one tune under two names, not two tunes
  joined [local, `audio/S1/EDITS-MUSIC.md`].
- Level by the meter: 0 to 32 s peaks 0.55 to 0.64, loudest reading 0.83 in about 32 to 37 s [local].
- **No public structure or timestamps found**: no notation, no chapters, no comments, no lyrics page for this cover. The
  Instagram audio page could not be read without login.
- Likely shape [inferred, not heard]: a 1.5 s lead-in, the tune's first statement from 1.5, a second section near 16.5,
  the highest and fullest phrase about 32 to 37, a last section from 37 that ends the track.

**Kadhal Rojave x Roja Jaaneman Violin**, Adharsh Arjun [web]
- Found only on Shazam: a single of that name, about two minutes, dated 2026-06-15 in the page data (date unconfirmed),
  composer A. R. Rahman. Not found on Apple Music or Spotify by search. "Roja Jaaneman" is the Hindi version of "Kadhal
  Rojave" (Roja, 1992): again one tune.
- Edits marks sections at 35 and 50.05 s; it reads louder than the Snehithane track on the meter [local]. The first mark,
  the exact length and the tempo are in Edits (`getMusicTrackDetails`, `beatMarkers`), not in our notes yet.
- No public structure or timestamps found.

## 3. How editors line a library song up with picture, and the limits

How it is done [web, guides and press]:
- Pick where the song starts (the hook), trim, and put cuts on the downbeat. Beat markers exist for exactly this.
- A pause is a split with a short fade each side. Never cut mid-phrase: fade the last second.
- Music lower than feels right under speech; lower it a second before a line and raise it after.
- A rise without keyframes is two copies in sync, one fading in over the other. Guides do not describe this; it is our
  own method and it is sound: copies on the same offset add up cleanly [local read-back: offsets equal to the ms].

Limits:
- "Videos with more than 90 seconds of the same song will be shared to Instagram without music" [local, app text]. Ours:
  Snehithane 22.9 s of timeline (43.7 s if every stacked copy is counted), Kadhal Rojave 19.6 s (26.7 s). Under 90
  either way. How Instagram counts stacked copies is not known.
- Saving to the Mac drops licensed songs always, so every check is by playback in Edits [local].
- Several songs in one reel: the Instagram app has allowed up to 20 audio tracks in one reel since July 2024, with trim,
  overlap and volume per track [web: Hypebot, Music Business Worldwide]. Edits took both songs and 9 music clips [local].
  **Whether the share keeps both songs is still untested and cannot be tested without sharing.** Only Sourabh can open
  the share sheet and read its warnings before he presses Share.
- Licensed music is for personal, non-commercial use, can be muted later if Meta's deals change, and is muted on boosted
  posts [web]. So: never boost this reel; YouTube and Facebook get the no-music or free-track master.

## 4. The method for our case

### Step 0, once: calibrate Edits on our own sound (15 minutes, no licensed audio involved)

1. Make a test file with ffmpeg: a 1 kHz tone, 30 s, with level steps 0, -6, -12, -20, -30 dB (5 s each), then 5 s
   steady.
2. New Edits project "CAL delete me", import it. On the steady part set clip volumes 1.0, 0.5, 0.25, 0.1, 0.05 on split
   pieces, and put a 3 s fade out and a 2.5 s fade in on two pieces.
3. Export it (allowed: nothing licensed in it; set resolution, aspect and quality together or the export fails) and
   measure with ffmpeg. This gives the real volume law (is 0.5 really -6 dB?) and the real fade curve.
4. Screenshot the clip at the zoom we will use: the steps give pixels per dB for the outline.
5. Rewrite the summed-gain table in `audio/EDITS-FINAL-NOTES.md` with the measured curve. If fades hold and then drop,
   the valley at 19 and the dip at 30.5 are shallower and later than planned, and crossfades between copies bulge.

### Step 1: map each song without hearing it

1. `beatMarkers` on a full-length copy of the song in a scratch project: write down the tempo and every downbeat in
   source time. Sanity check: bars of 4 beats, steady spacing. Compare the three popular segments with the downbeats and
   note which ones sit on a bar line.
2. One-bar meter scan (removes the meter's drift): trim the scratch clip to exactly one bar, volume 1.0, no fades,
   video muted, play across it, read `sampleOutputLevel`. Slip to the next bar, repeat. 24 readings give a per-bar level
   map of the whole 64 s. Do the same for Kadhal Rojave.
3. Screenshot the full song clip, no fades, timeline zoomed in, and read the outline per second with the pixel script
   (the one-off used here: rows of the clip, dark purple pixels, top edge per column).
4. Write the map to `audio/EDITS-SONG-MAP.md`: bar number, source time, meter peak, outline height, section marks.

### Step 2: Scene 1 (cue sheet `audio/S1/MUSIC-CUE-SHEET.md`)

Keep the built volume shape (clips A1 to A3, B1 to B4). Change only the slip of each part, all copies of a part together
so they stay in sync. Slip is at most half a bar (1.3 s) either way.

- **Part A (13.5 to 24.5).** The cue sheet's two peaks, 16.0 and 21.0 to 21.5, are two bars apart at this tempo
  (5.33 s). Slip part A so a downbeat falls on 16.0. Then bar lines sit at about 13.3, 16.0, 18.7, 21.3 and 24.0: the
  entry, the first peak, the valley, her-leaving peak and the exit each land on a bar line with one move. Tolerance
  0.15 s.
- **Pause (24.5 to 27.5).** Nothing. It hides the jump between part A's and part B's places in the song.
- **Part B (27.5 to 39.4).** The only frame-exact moment is the match cut at 36.433. Slip part B so a downbeat is within
  0.1 s (3 frames) of the cut. Bar lines then fall at about 28.4, 31.1 and 33.8: the full section starts on 31.1 (cue
  sheet 31.5) and the tear drop (30.37) falls just before it. Keep the re-entry at 27.5 with its 0.5 s fade: it becomes
  a short pick-up into the bar at 28.4. After the slip, check from the song map that the fullest bars (source 32 to 37)
  still cover 31.5 to 36.5.
- **Which downbeat on the cut:** today source 36.93 is on the cut, so the section Edits marks at 37.0 starts as the
  picture cuts and then fades for 3 s. If the downbeats show 37.0 is not a bar line, move to the nearest one. Whether a
  new phrase should start on the cut or the old one should end there is a question for his ears (check 5 below).
- Leave out the two tiny dips under the cry (31.3 to 32.2, 33.5 to 34.1). Under 3 dB, they cost two more clips each.

### Step 3: Scene 2 (design in `audio/EDITS-FINAL-NOTES.md`, clips C1 and C2)

- One hard anchor: head to shoulder at 58.23. Slip C1 and C2 together so a downbeat sits there. Today the marked section
  at 50.05 is placed on it: confirm 50.05 is a bar line.
- Entry on his head lift (44.80) is under a 3 s fade, so it only needs to start near a bar line.
- End: let the fade out finish on a bar line at or just before the dissolve centre (64.37), never after it, so Simple
  Duet never meets it.
- The level is very low (0.05 and 0.03). On a phone it may vanish. That is for his ears.

### Step 4: Sourabh listens (about 3 minutes, in Edits on the Mac, space bar, from 0:10 to 1:08)

| # | Time | Listen for |
|---|---|---|
| 1 | 0:00 to 0:13.5 | no music at all under the five lines |
| 2 | 0:13.5 to 0:16 | the violin comes in on a clean note, not mid-note |
| 3 | 0:21 | the swell as she is gone; then out by 0:24.5 without a chop |
| 4 | 0:24.5 to 0:27.5 | only rain; the return at 0:27.5 feels like a start, not a jump |
| 5 | 0:31.5 to 0:36.4 | full under the tear, his cry still heard; the strongest note ON the cut |
| 6 | 0:36.4 to 0:39.5 | it rings into the morning and leaves in 3 s |
| 7 | 0:44.8 to 1:04.4 | Kadhal Rojave: heard at all? lifts on head to shoulder? gone before the next music |

Answers as "ok", "early" or "late" (and by how much, roughly) are enough for the agent to slip by a beat (0.67 s) or a
bar (2.67 s).

**Faster for both of us:** he plays the song clip alone in Edits and drops a hand beat marker at each place he calls
"main tune starts", "biggest swell", "quiet bar". The agent reads the marker times with `beatMarkers` and aligns to
them. The marker button's name in the Beats panel was not checked here. He may also listen to the track on Spotify,
Apple Music or YouTube (plain streaming) and send three times.

## My honest view

- "Copy the scratch shape exactly" can only be half done. The level curve can be copied. The scratch shape also came
  from that player's phrasing, and this is a different recording of the tune. Getting phrases onto the picture matters
  more to the ear than matching the old curve to 2 dB.
- Seven stacked clips on five tracks for one scene is fragile: one stray drag breaks the sync. Read the offsets back
  after every change (the worker does).
- The biggest unknown is not placement. It is whether Instagram keeps two licensed songs, stacked, when he shares. If it
  drops the music, Scenes 1 and 2 go out with no score. Decide the fallback before posting.

## Not found or not verified

- Any public timestamp, notation or section list for either cover.
- Kadhal Rojave's exact length, tempo and release date outside Edits.
- Edits' fade curve and volume law (step 0 measures them).
- How the 90 s rule counts overlapping copies; whether two licensed songs survive the share.
- Meta's own help pages on Edits music could not be fetched; limits above are the app's own strings from our earlier
  research (`docs/research/instagram-edits-desktop-mcp.md`).

## Sources

Local: `projects/thoda-waqt-hi/audio/S1/MUSIC-CUE-SHEET.md`, `audio/S1/EDITS-MUSIC.md`, `audio/S1/EDITS-TEST-REPORT.md`,
`audio/S2/EDITS-MUSIC-TOOLS.md`, `audio/EDITS-FINAL-NOTES.md`, `audio/edits-final-timeline.png`, `anim/JOIN/JOINS.md`,
`docs/research/instagram-edits-desktop-mcp.md`.

Web:
- Apple Music, the Snehithane single: https://music.apple.com/us/album/snehithane-x-chupke-se-violin-instrumental-single/1853473775
- Shazam, the Snehithane single (89 BPM, credits): https://www.shazam.com/song/1853473776/snehithane-x-chupke-se-violin-instrumental
- Spotify track: https://open.spotify.com/track/5bNsFssyuxUVHB5LGQLjvV
- YouTube (DistroKid upload): https://www.youtube.com/watch?v=PlH2tIRo9zM
- Shazam, another Adharsh Arjun single (label, credits): https://www.shazam.com/song/6791074777/ennavale-x-sun-ri-sakhi-violin-instrumental
- CineD, Edits for Mac (waveforms, Beats panel, keyframes): https://www.cined.com/instagram-edits-for-mac-released-multi-track-timeline-lut-import-and-watermark-free-4k-export/
- Social Media Today, beat markers, 2025-05-13: https://www.socialmediatoday.com/news/meta-adds-more-features-edits-app-beat-markers/748043/
- Social Samosa, keyframes and audio tools, 2025-06-25: https://www.socialsamosa.com/news-2/instagram-keyframe-editing-audio-tools-to-edits-app-9404932
- Edits Guide, music and audio how-to (unofficial): https://editsguide.sbs/tutorials/music-audio/
- Epidemic Sound, Edits overview: https://www.epidemicsound.com/blog/instagram-edits/
- Hypebot, multiple audio tracks in Reels, 2024-07-17: https://www.hypebot.com/instagram-reels-adds-multiple-audio-tracks/
- Music Business Worldwide, up to 20 tracks (page blocked, headline only): https://www.musicbusinessworldwide.com/instagram-users-can-now-add-up-to-20-tracks-to-a-single-reel1/
