# Reel six learnings

- 2026-10-21, S1 draft 1 rejected ("completely bullshit... try to be a better director, don't rush things"): 9 s for
  ring, refusal, cut to Nani and her line was far too fast for feeling to rise; Mummy's face never shown (hands-only
  hid the choice the scene is about); no expressions carried it. Next: a SILENT S1 (no lines), Mummy's face shown
  making the choice, expressions and held frames, camera angles with a reason, smooth moves, let the ring last.
- 2026-10-22, silent S1 (18.3 s) passed QA but Sourabh reshaped it: the phone in frame 0 was drawn far too big (read as a
  tablet: check prop scale against a body part, e.g. a phone is about a foot long or less); Mummy's half too long (9 s),
  the hook must land in 3 s (ring, irritated face, ignore); no happy expressions (faint smiles on both faces). His flow:
  irritated face, slow zoom into the ringing phone, through the screen into Nani smiling, wide courtyard, push to her
  face as the smile fades, her sad line, back to the clay. Built as S1 v3 (16.1 s, `STORYBOARD-S1-v3.md`), QA PASS on
  draft 4 (`reviews/qa-s1-v3-draft-4.md`).
- Screen-into-scene transitions: the image and its screen overlay must sit in ONE transform wrapper and dive together
  until the frame is all screen; a separately scaled overlay detaches (two screens, peeking bezel). Keyframes must be
  frame-exact (float rounding gave a 1.6x one-frame jump). Opacity steps at most 0.15 per frame; run flicker_scan.
  It took 3 QA rounds: give the builder the exact mechanism the first time.
- A smile "fading" needs the mouth corners drawn DOWN in the final state, not neutral; QA read level corners as content.

## 2026-10-22: replot to v5 "Agli Diwali"
- A hook needs a villain beat: love offered, a no, the hurt face held (part 1's mechanic). "Baad mein karti hoon" was
  too polite to cost anything. Mattresses on the floor made the excuse visible ("room for guests, not for her").
- Three engines (ladder, two houses, her side) all found "Kuch nahi... Happy Diwali" (she withdraws her own ask):
  a beat several writers find independently is a strong one.
- Sourabh: cut between worlds early, stay on one character late; too many scene changes look bad.
- All three reviews missed the implied death with only the flame going out; the "Agli Diwali" card (pays off the
  hook's promise, empty step, dusty bag) fixed it for every viewer in round 2.
- Viewer critics both found the spoken "comment karo, aur follow karo" after a silent sad ending "like a shop";
  Sourabh kept it. Watch the CTA drop in analytics.

## 2026-10-22/23: build learnings (fold into skills when the reel is done)
- Sourabh reviews scene by scene and catches faces at full size: face patches ghost, wipe mouths, leave doubled mouth
  corners; mouths drawn open freeze as grins in pauses. Fix that worked: every emotional beat a full panel; mouth sheets
  drawn by ChatGPT from the face crop with a true closed-lips state; mouthcheck strips checked by me before render.
- Never fade one face over another (pose swaps = hard cuts; people changes = short dark dip; inserts = hard cuts).
- Agent QA missed things he saw (pasted faces, face-over-face dissolves) until QA was told to crop every 3rd frame
  of every face at 2x and check every transition frame by frame.
- Props must make sense: no utensils in a travel bag; nobody sets out bowls when nobody is coming; a real old travel bag.
- Music: he wanted a continuous bed (the spotted in-and-out score felt off), louder in gaps; a hard music cut at the
  climax felt odd: release the tension layer and let the melody ring out one note over the smoke instead.
- Endings rejected: aerial top view, B&W crying family; kept: empty house, padlock, dead tulsi, ticking clock.
- CTA: share first, no judging ("Jo ghar se door hain..."), warm memory question, short, follow spoken; narrator sad,
  no sigh at the start.

## Posting (2026-10-23)
- The API upload failed on Meta's side ("both HD and SD progressive failed to transcode", 0 bytes received) on a clean
  110 MB file; Chrome (chrome-devtools upload_file) posted the same file at once. Fallback works; switch sooner.
- tmpfiles cover links expire within the hour: re-check the link (must be image/jpeg) right before EVERY post attempt.
- Chrome caption: execCommand('insertText') with "\n" drops line breaks and glues lines ("#AIjugaadMusic:"); insert
  line by line with a Shift+Enter keydown between lines, then read the textbox back before Share.
