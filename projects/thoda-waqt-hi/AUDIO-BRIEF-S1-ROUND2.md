# Scene 1 audio, round 2: Sourabh's notes (2026-11-16)

Same rules as `AUDIO-BRIEF-S1.md`. You are a worker agent: never call the advisor. Do not commit.

## His notes

1. **More pain in his voice (the lead, Chinku `BETA`) when he speaks.** "Tumne kaha tha... kabhi chhodkar nahi jaogi."
   Today it reads too composed. Re-voice only this line: hurt you can hear, voice catching or cracking on "kaha tha",
   a swallow or a shaky breath inside the "...", the second half barely holding together ("nahi jaogi" almost breaking).
   Still quiet and held in (he is an adult who does not cry yet; tears come on his knees), never a whisper, never
   shouting, never theatrical sobbing. Strong valid v3 mood tags; make 4 to 6 takes, pick the most pained one that
   still sounds like a real man holding it in, keep the runner-up on the page. If the new line is longer, shift every
   later beat and update `timing.json` (keep the picture-relevant gaps: the pause before "Kaha tha to?").
2. **Rain a little lower** under the dialogue: about 2 dB overall from 0 to 22.7 s, ducks under the lines kept.
3. **Background music, starting slowly after her dialogue.** Follow the spotting sheet in
   `docs/research/breakup-rain-scene-music-2026-11-16.md` part 2 exactly (seed chord 23.4 s, held through her exit,
   piano melody about 30.6 s, hold on the knees, cello from 36.4 s, crest just after the first sob and under the cry,
   thin to piano, carry past 47.7 s and ring out about 4 to 6 s later on its own note, then stop for now). Rain steps
   down as the sheet says. Times move with any shift from note 1. Load `reel-sound` and `sound-mix` first.

## Music source

- First: **Gemini Lyria**, instrumental only, in the agents' Chrome ("personal chrome m5", memory `agents-chrome.md`;
  load the `chrome-browser` skill; only your own tab group; close every tab you opened when done). Use the prompt in
  the research file part 3. Make 3 takes. How it went last time: `projects/everyday-ai-totli-zabaan-hi/music/`
  (MUSIC-OPTIONS.md section 5: the free app makes 30 s; if only 30 s, plan the cue so it fits or stitch on phrase ends,
  cut on note onsets). Check each take for drums, percussion, vocals, big hits: drop any that has them.
- If Lyria is blocked or no take fits: Scott Buckley "Hiraeth" or Kevin MacLeod "Lost Time" (CC BY 4.0, links and
  credit lines in the research file). Put the credit in `CREDITS.md`.
- Never ElevenLabs for music.

## Output

- Your best full mix as `S1-mix.wav` / `.mp3` (the old one is replaced; git is not the archive for audio, so keep the
  round-1 mix as `S1-mix-r1.mp3` until he approves, then it is deleted).
- On `listen.html`: the new full mix first; below it, full-mix alternates only (other music takes, the runner-up line),
  each labelled in one line. No partial samples.
- Re-run the gates (edges, dropouts, loudness, phone and mono). Test the tear tick with the music on; if the music
  covers it, drop it.
- Report in under 12 lines: what changed, the music used and why, the new length, anything unsure. Then stop.

## Addendum: the goal (Sourabh, 2026-11-16, after round 2 was sent)

"People should start feeling the pain of the character from this scene only, from the first 40 seconds. Then only we
will succeed." So Scene 1 must hurt on its own, not save the feeling for Scene 2:
- Do NOT hold the S1 crest back for S2 (overrides the research file's "restrained S1" rule). Still piano + cello
  (soft strings allowed), never drums, percussion or big hits; the cry stays on top of the music.
- His crying on his knees must read as CRYING held in (catching sobs, wet breaths, a broken exhale), not as shaky
  breathing. Round 1 classifier heard only gasps and sighs: re-take the non-verbal crying in Chinku until it reads as
  crying, still adult and held in, no wailing.
- His line: lean further into the pain (note 1).
- Scene 1 is the HOOK (Sourabh): timing is not fixed; any pause that does not add feeling may be cut later. Do not
  trim in this round (he wants to hear the build, then discuss). In your report add "Pause candidates": each gap you
  would shorten or cut (start to end seconds, what is in it, why it may lose people).

## Addendum 2: Sourabh's reference reel (read `docs/research/ref-reel-breakup-edit-2026-11-16.md`)

Change the music shape toward it (superseded by addendum 3: a test option, not an override):
- Her lines stay without music (or at most a very thin, bass-less hint). Right AFTER "Ab mann badal gaya" the tone
  changes clearly and soon: the music arrives within about 2 to 3 s of her last word (it may rise out of the muffle and
  bloom on the snap back at 25.4), not 8 s later.
- After that the music LEADS: well forward, close to the level of his breath and crying (there are no lines after 22.7),
  never on top of the cry. Rain steps down under it.
- One drop-out before the final blow: about 1 to 1.5 s before the knee splash the music thins to almost nothing, the
  splash and his first breath land dry, then the music returns fuller (the cello).
- Still instrumental (piano, cello, soft strings), no drums or big hits.

## Addendum 3 (Sourabh): the reference is a reference, not a template

Do not copy it. Treat addendum 2 as one option to TEST, not an override. Build the main mix the way you judge best
for our scene and his goal (a stranger feels his pain in Scene 1), and give the reference-shaped version (fast tone
change, music leading, drop-out before the splash) as one full-mix alternate on the page, so he can hear both.

## Addendum 4 (Sourabh heard the 3 Lyria takes): too similar

"All three look similar, similar voice, similar everything; only a few differences." Make NEW Lyria takes, each a
clearly different style and instrument set (music has no borders: any country, any genre). For example:
1. Anime film score: solo piano + strings, bittersweet (Your Lie in April / Shinkai feel).
2. Indie / alt sad pop instrumental: muted electric guitar, warm bass, a soft slow pulse (no hard drums), the
   "song opens" feel of his reference reel.
3. Ambient cinematic: reversed swells, low drone, distant piano notes, wide and cold (rain at night).
4. Acoustic: fingerpicked nylon guitar + cello, intimate, raw.
Each prompt names a different key and tempo. Before putting a take on the page, check it is clearly different from the
others (instruments, rhythm, colour); drop near-duplicates. The page's alternates = full mixes, one per style, each
labelled by style in one line. Close every tab you opened.
