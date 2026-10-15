# Reel four part 2: learnings (append per session)

## 2026-10-08 (session nineteen): from 2:58 to 2:11, posting tools

- Trim pass: process beats (searching, headphones, walking, phone setup) are the filler; emotional beats stay held.
  Sourabh's rule: fewer frames on emotional beats, one drawing held with a slow push; no mid-shot swaps between
  separately drawn faces ("pain to the eye"). Lip flap: open on the word's first frame, stay open through the word,
  shut in real pauses; breaths never open the mouth (v3c/v3d gate).
- Hook v14b/c: 1.6 s on her wet eyes (only clock ticks, no room tone, no music), clang, "Beta? Kya hua?", title with
  "Ek ghanta pehle" only. "Part 1 nahi dekha" line dropped.
- Blind critics (Opus + Codex, 4 rounds): 6.5 -> 7.0 -> 7.0 -> 7.5. They see 2 fps stills only: they cannot judge
  held-frame emotion or sound; use them for clarity/length, not for feel. Rejected by Sourabh: hook sticker, small
  PART 2 pill, scold replay, repeating part 1's held-plate device.
- v3 story beat (his idea): after the kaju katli he sees she is still a little sad, thinks "Mummy... abhi bhi
  udaas hain.", picks up the spoon himself; "Khaana kha lo" removed. Inner-voice pauses: keep very short (0.1 s).
- Cover: same design as part 1 with a bigger "Part 2" pill (thumbnail readability).
- Trial reels are not on instagram.com; phone app, or the API (scripts/ig_publish.py, insta-upload skill).
  The API cannot upload a local cover (public cover_url or thumb_offset only).

### Mistakes and fixes this session (for the role skills planned next session)

Editing (director/editor):
- Cutting by critics alone: 4 blind rounds moved the score only 6.5 -> 7.5; Sourabh's own notes (held frames, no
  drawing swaps, kill dead air at 1:05, cut "Perfect nahi chahiye", 2 s spoon-to-song, no headphones transition, no
  hall walk) did more. Critics on 2 fps stills cannot judge held emotion, lip sync or sound: use them for clarity and
  length only, never let them override his feel.
- Trims must keep shots he just asked for (critics wanted the take shot cut right after he added it).
- Name collisions: "version two/three" already existed when he said "make this version 2/3"; always pick a fresh name
  (p2-v3, p2-final) and say which file is which.
- Build switches pile up (S3_HELD S4_HELD S7_HELD FILLER SINGLE V3 V3B GATE2 V3D): fine for safety, but the final
  should be frozen into one documented build line before the next reel.

Animation (actor/animator):
- Lip flap: the old gate opened on breaths and faint onsets (3-frame blips); fixed by: open only within 12 dB of the
  shot's speech level, fill gaps under 0.13 s inside a word, close in pauses of 0.15 s or more, drop isolated short
  open runs. Always check mouth frames against the voice stem frame by frame (crop the mouth, tile 14x3).
- Mid-shot swaps between separately drawn faces jump visibly; one drawing per shot plus a slow push reads better.
  Same-drawing patches (eyes only) are fine.
- Long silent holds inside a stalled line (1.3 s) read as dead air and make the flap look wrong; keep hesitations
  about 0.3 s.

Art (artist/designer):
- A closer "him" needed a medium shot (56 percent of frame) to make his face readable: a sanctioned exception to the
  half-frame rule; full-body redraws at half frame do not enlarge the face.
- The v3 thought shot borrowed `p2s9-panic-near` (wide-eyed, front-facing): reads "uh-oh", not "she is still sad";
  plan a new drawing for new beats instead of borrowing.
- Covers: he wanted series continuity (same cover as part 1, bigger Part 2 pill for small screens) over new options.

Sound:
- A fixed-window level calibration made a far car in S3 play 5 dB too loud for several versions; level FX on their
  own peak, not a time window.
- Hooks: only clock ticks before the clang (no room tone, no rustle, no music).

Tools and process:
- Agents: one long-lived builder agent across many small changes worked well (context kept); it once overwrote a
  render name and restored it: brief "new names only" every time, and check outputs.
- Instagram web: Chrome may be logged in as another account (check "Edit Profile" on @sourabh.anime before
  posting); web has no Trial toggle and no reel alt text; caption via typing works (Escape after hashtags,
  caret to end via JS before the music line); verify the caption text before Share.
- Meta API: new apps only offer Facebook Login setup; IG must be linked to the Page (Page settings > Linked
  accounts); skip business_management (it pulls business portfolios); extend in the Access Token Debugger; Page
  token from GET /{page-id}?fields=access_token (me/accounts is empty once the Page sits in a portfolio). The API
  cannot upload a local cover. Never print tokens: the first short-lived token leaked into a URL in my context.
- Codex runs need images attached with `-i` and the brief in a separate scratch folder (blind).
