# Report, job 3B: Telugu dub video v2 (Telugu text, mouths on the Telugu voices)

**Result:** `media/view/PREVIEW-te-v2.mp4`. It has the posted reel's picture and cuts to the frame (4223 frames,
140.766 s, 30 fps, the same as `out/final-instagram-c.mp4`). The audio is `audio/dub-te-v2.wav` exactly.
QA: **PASS**, 0 critical, 0 major, 4 minor (`reviews/qa-PREVIEW-te-v2.md`). Nothing committed. Not opened in QuickTime.

## What was re-rendered

Seven of the nine scenes, from Telugu copies of the posted compositions in `video-te/compositions/`. The Hindi project
was only read, never written.
- **hook, S1, S3, S5, S7:** mouths only (plus "Amma" in S1).
- **S2:** mouths and all the text.
- **S4, S8:** text only.
- **S6** (lock-screen photo, no talking, no code text) is taken unchanged from the posted master, frames 2677 to 3096.

**How the mouths work:** each Telugu beat in `audio/dub-te-v2.json` (17 beats plus 3 hook pieces) goes through
`scripts/lipflap.py` on its own. Its states go on the posted timeline in its speaker's track (Mummy or Beta). Each
talking shot then reads only the track of the person whose mouth is on screen, from its first frame to its last. So a
mouth never moves on another voice, and it is closed in every pause. Every beat sits within 3 ms of where the dub plays it.

**Pull:** only the 97 images the seven compositions use (217 MB, hash-checked against the Hindi `MEDIA.json` commit).
They went into OUR folder (`video-te/hf/`), not into the Hindi project.

## Every changed text (old > new)

| scene | old | new |
|---|---|---|
| S1 calendar ink | Mummy | Amma |
| S2 sticker | Maps kholo > Ask Maps > bolke poocho | Maps open cheyyandi > / Ask Maps > maatlaadi adagandi (two lines, 58 px as before) |
| S2 card 1 (her) | Birla Mandir jaana hai. | Birla Mandir ki vellali. |
| S2 shoulder card (her) | Raaste mein mithai ki dukaan batao, | Daarilo sweet shop cheppu... |
| S2 quote | ...aur paidal kaise jaaun? | ...nadichi ela vellali? |
| S2 answer, full screen | Paidal lagbhag 21 minute lagenge. | Nadichi velithe sumaaru 21 minutes. |
| S2 card 2 | Aapke raaste mein Gole Market padega, | Mee daarilo Lakdikapul vastundi, |
| S2 card 3 | jahan mithai ki dukaanein hain. | akkada sweet shops unnayi. |
| S2 map labels (two) | Gole Market | Lakdikapul |
| S2 map chip | Mithai ki dukaanein | Sweet shops |
| S2 route chips (two) | 21 min paidal | 21 min walk |
| S4 wish 1 | Neha: Happy birthday Mummy! | Neha: Happy birthday Amma! |
| S4 wish 2 | Mausi (M): Janamdin mubarak ho didi | Chinni (C): Puttinaroju subhakankshalu Akka! (39 px so it fits the card) |
| S4 wish 3 | Padosan: Happy birthday bhabhi ji | Pakkinti aunty: Happy birthday aunty garu! |
| S4 time label (x3) | abhi | ippude |
| S8 CTA | Aap Sourabh hote / toh kya karte? | Meeru Sourabh aithe / em chestaru? |
| S8 CTA | Comment karo | Comment lo cheppandi |
| S8 CTA | Us bhai ya behen ko bhejo | Mee intlo vaallaki pampandi |
| S8 CTA | Part 2 jald aa raha hai | Part 2 tvaralo vastundi |
| S8 CTA | Follow | Follow (unchanged) |

All the S2 words, the S2 pin, label and chips, and the S8 cards are timed to the Telugu words. Word onsets were measured
with Whisper word stamps plus the loudness envelope (`video-te/words/`, `s2-words.json`, `s8-times.json`). The S4
lock-screen cards appear at the same place and time as before.

**Kept on purpose:**
- the S6 crayon card "Happy Birthday Mummy" (baked into the art; job 1 advised keeping it)
- the game HUDs
- "Neha / voice note"
- the card spelling "Sourabh" (the narrator's roman in the json says "Saurabh"; the name on screen stays the brand spelling)

## QA result (details in `reviews/qa-PREVIEW-te-v2.md`)

- **Frames:** every scene join frame matches the posted frame at the same index. Unchanged picture is 45 to 65 dB PSNR
  against the posted master; S6 is 54 dB. The text-free regions of S2 and S8 are 47 and 48 dB, so the timing is exact.
- **Audio:** the track in the MP4 against `dub-te-v2.wav` has lag 0 and a residual of -57 dB (AAC noise only).
  Loudness is -13.9 LUFS, -1.5 dBTP.
- **Scans:** no black, frozen, flash or dropout frames. The only silence is the hook's designed pause.
- **Mouths:** all 16 talking shots checked in the render (`video-te/lipcheck.py`). The mouth changes on its Telugu
  syllables and shows no unexplained movement. The dim grey "give" flash in S7 was checked by eye.
- **Minor 1, worth his look:** Ask Maps' Telugu answer is 0.67 s longer than its slot, so on its cards the last words
  are typed up to 0.8 s before they are said. This keeps each sentence complete before its cut, and it reads like an
  assistant reply streaming in. To make the text land exactly on the words, shorten the two pauses inside beat 06 in
  the audio, then rerun `build_te.py` and re-render S2 only (about 30 s).
- **Minor 2 to 4:** each S2 answer card is complete for about 0.4 s before its cut (the Hindi was shorter still). The
  sticker's second line is tight but inside its box. His shout runs 0.13 s past its shot (off screen).

## Not done / notes

- **One disagreement with Job 3A's json note.** The note says echoes have "no mouth", but the posted reel moves the
  mouths in the three grey flashes in S7 (on the Hindi echoes). I kept the posted design, so the mouths move on the
  Telugu echoes. To have no mouths there, delete the S7 ranges in `b_s7()` in `video-te/build_te.py` and re-render S7.
- The QuickTime play-through is his, per the brief.
- Heavy media left in our folder, untracked, for `media.py push`: `video-te/hf/` (207 MB, a copy of Hindi assets
  already on HF), `video-te/out/` (177 MB, the scene renders), `video-te/qa/` (13 MB of frames). `video-te/hf/` can
  simply be deleted once the reel is done.

## Files (all in `video-te/`)

- `build_te.py`: makes the Telugu compositions and render folders from the Hindi ones. Run it as
  `python3 build_te.py ../audio/dub-te-v2.json`.
- `text_te.py`: the S2 and S8 text changes.
- `pull_assets.py`: the selective HF pull.
- `words.py`, `translit.py`: Telugu word timings, shown in Latin letters only.
- `render_all.sh`: renders the seven scenes; it never overwrites.
- `join-te.sh`: the frame-exact join plus the audio mux.
- `psnr.sh`, `pair.sh`, `lipcheck.py`, `check_align.py`: the checks.
- `mouths.json`: the per-speaker states.
- `text-changes.json`: the text change list.
