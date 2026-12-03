# Report, job 1: Telugu dub of "Mummy ka Birthday" part 1

Review page: http://127.0.0.1:8770/review.html (served by `scripts/serve_listen.py`; the page also plays the voice-free bed).
No voice was generated. Nothing was committed.

## 1. Bed verdict: YES, a clean voice-free bed exists for the whole 2:20 (proven)

How the posted audio is built: `join-c.sh` = `video-v9c/hook/hook.wav` cut at 13.90 s + `video-v9b/mix/mix-full.wav`.
`mix-full.wav` (from `mix.sh`) = `voice-full-b.wav` + `music-full.wav` + `foley-full.wav`, then one static gain (+6.3 dB) and a
true-peak limiter (-1.9 dB). `hook.wav` (from `hook/audio.py`) = three voice slices from `voice-full-b.wav` + SFX + simmer, limited.

Where each Hindi voice lives:
- Hook voices ("Beta!", "Aaj kheer...", the shout): baked into `hook.wav`. They are NOT in any other stem, so a voice-free
  hook is a re-run of `audio.py` with the three voice cues muted. Done: `bed/hook-bed.wav`.
- `her-voice.wav`: not in the audio at all. It is the isolated voice the hook's lip flap was computed from (`hook-c.html` line 81).
- S7 grey-flash echoes, Neha's voice note, Ask Maps reply: all in `voice-full-b.wav` (made by `assemble-b.py`: `echo()`,
  beat `12-neha`, beat `06-paidal`). `music-full.wav` uses the voice only as the ducking envelope (no voice audio inside);
  `foley.txt` holds only SFX files.

Proof (`bed/build_bed.py`, numbers in `bed/proof.json`):
- Rebuilt `hook.wav` vs the original: residual -240 dB (bit for bit).
- Rebuilt `mix-full.wav` vs the original: residual -240 dB (bit for bit; same gain and limit found).
- Rebuilt full reel audio vs the posted MP4's AAC audio: residual -57.1 dB against a -17.5 dB signal (only codec noise).
- In every one of the 20 Hindi line windows, the bed sits 8 to 35 dB under the posted level (silent where the hook voices were),
  and posted minus the rebuild leaves -50 to -69 dB.
- `bed/bed-full.wav` (and `bed-full.mp3` for listening) = hook bed (0 to 13.90) + music + foley through the same gain
  and limiter: -22.4 LUFS, on the posted timeline.

One caveat: `music-full.wav` is ducked to the HINDI line timings. Telugu lines that sit in the same slots duck correctly.
For the dub mix, run `b_mix()` in `bed/build_bed.py` with the Telugu voice track in place of `voice-full-b.wav`.

## 2. Slot table

`slots.md` (also `lines.json` and the review page). It has 20 spoken items: 3 in the hook, 14 lines in S1 to S8 and 3 echoes.
Times come from `assembly-b.json` and `hook/timeline.json`, with speech extents and inner pauses measured on `voice-full-b.wav`.
They are confirmed against the posted audio by the per-line levels above. No Whisper model was installed, so this was confirmed
by loudness, not by transcription.

## 3. Scripts

- `script-te.txt`: Telugu script | roman | English | slot | estimate per line
- `script-te-roman.txt`: roman + English
- Both come from `build_review.py`. Edit the table in it and re-run.

Choices made: Mummy calls him "Nanna" (and "Kanna" once, in the tender line); he calls her "Amma"; Neha calls him "Annayya".
Kheer becomes payasam and gajar halwa becomes carrot halwa. "Dimaag kha rahi ho" becomes "burra tintunnav" (the same idiom).
Temple prasad becomes "gudi prasadam". "Eleven" is spoken in English. The CTA's "us bhai ya behen" becomes "mee intlo vaallaki"
(whoever at home): it is shorter and fits every viewer.

## 4. Lines that did not fit at first, and the fixes

The estimate is Telugu syllables at the Hindi take's own speed plus its pauses. It is rough; the real take decides.
- 01 narrator, 02, 04, 07, 09 (5.9 s in a 5.05 s slot that his shout cuts off), 12, the echo e2 and 14 ran 0.3 to 0.9 s long.
  I cut words in each, never planning to stretch the audio.
- 05 (her question) is now English, which is shorter (see 6).
- 08 "Amma, tarvata! Akkada pettu" became "Amma, tarvata! Pettey." "Tarvata!" must end by the 54.01 cut.
- e2 echo is now "nee kaju katli...", cut from the 07 take.
- Still a little tight, and fine: H3 (+0.18 s, into 8.7 s of hook silence, off screen) and e3 (+0.15 s, 1.15 s free).
- Tight by design: 09 has 0.05 s of room because he cuts her off. If the real take runs long, cut "Ivvala..." shorter.

## 5. On-screen text

Full list with times: `onscreen.json` and the review page. Everything is code-drawn (cheap) except one item:
- Code: S1 calendar ink "Mummy" (to Amma); S2 sticker "Maps kholo > Ask Maps > bolke poocho"; S2 word-by-word Ask Maps
  caption cards (both lines); S2 map labels "Gole Market", "Mithai ki dukaanein"; "21 min paidal" (to "21 min walk");
  S4 wishes (Neha, Mausi, Padosan and their text); S8 CTA cards (4 lines + Follow). Unchanged: game HUDs, clocks, "Neha / voice note".
- Baked in art: S6 lock-screen photo, the child's crayon card "Happy Birthday Mummy". I suggest keeping it: urban Telugu
  kids say "Mummy" too, and changing it means a redraw.
- The hook has no text.

## 6. Ask Maps in Telugu: NOT PROVEN

Google's India posts name only English (Ask Maps launch, 12 Mar 2026) and Hindi ("rolling out Ask Maps in Hindi",
6 Aug 2026). No source names Telugu. Gemini in Maps (Nov 2025) is reported as nine Indian languages, but no page I found
lists them.
Sources:
- https://blog.google/intl/en-in/products/explore-communicate/ask-anything-about-any-place-on-maps-with-gemini/
- https://blog.google/intl/en-in/products/ask-maps-gets-more-helpful-in-india/
- https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini/
- https://cxotoday.com/news-analysis/google-maps-taps-into-gemini-for-more-accurate-real-time-alerts-smarter-voice-navigation-in-indian-languages/

Draft choice: she asks Ask Maps in simple English and it answers in English, which is real and supported. Her own lines stay Telugu.
A Telugu version (ALT-05/06) is in the scripts in case a real run on his phone shows Telugu works.

## Open risks

1. **Ask Maps language** (above). Sourabh decides: English to Ask Maps (my pick), or a real Telugu run on his phone first.
2. **Lakdikapul** replaces Gole Market (Hyderabad, near Birla Mandir, has a metro exit like the S2 picture). Confirm with a
   real Maps walking route before the voice. The "21 min" on screen must stay true for the route shown.
3. **Lip flap.** Mouths are per-frame data computed from the voice by `scripts/lipflap.py`. Telugu takes will not match the
   Hindi mouth timing. Either re-run lipflap on the Telugu takes and re-render the talking scenes (needs that scene's art pulled
   from HF; size not checked), or accept the Hindi flap (the syllable rhythm differs).
4. **Hook and echoes are cut from the Telugu takes.** Takes 02, 07, 09 and 10 must be recorded with clean gaps around
   "ela unnanu?", "nee kaju katli", "Nanna! Payasama, carrot..." and "Podduti nunchi burra tintunnav".
5. **The Telugu needs a native ear.** The draft is plain spoken Telugu by intent. A Telugu speaker should read it once
   (regional words: "Pettey", "entamma", "burra tintunnav").
6. **Pull size and extra files.** The listed files were 415 MB, not about 250. For the hook proof I also pulled 5 tiny Kenney SFX
   (impactMetal_*) from HF into a scratch folder, not into the Hindi project.
7. **Neha** is a real person's approved name. Her Telugu voice is a new voice choice for the next job.
