# Directing comedy dialogue and reactions (caption + frame notes, 2026-10-13)

Research grade: every rule here is a GUESS until a reel uses it and Sourabh judges the result. Times are mm:ss into
the video (caption 10 s bucket, or the frame second where a tile was read). Captions:
`captions/<id>.*.vtt` (git-ignored, local only).
Already known and not repeated here (see `../filmmaking-shorts.md`): shot sizes, hold lengths for silent beats,
tennis-match cutting, J and L cuts, Ken Burns, punch-in. All sources are 16:9 live action or boards; every 9:16
translation is ours and marked [obs].

## Sources

| id | Length | What it is | Weight for us |
|---|---|---|---|
| 3FOzD4Sfgag | 8:00 | Every Frame a Painting, "Edgar Wright: How to Do Visual Comedy" (11.3M views) | Setup vs punch, frame entries and exits. High |
| 5UE3jz_O_EM | 7:05 | Every Frame a Painting, "Joel and Ethan Coen: Shot / Reverse Shot" (4.1M) | Singles with environment, pause rhythm, listener holds. High |
| FobYdp19LR0 | 11:42 | Toniko Pantoja (TV and feature story artist, DreamWorks trainee), "Common mistakes beginning storyboard artists make" (540K) | Drawn boards of our exact failures. High |
| mn2Dcy-NDTw | 5:57 | "The Sustained Two-Shot" (Every Frame a Painting channel listing, 623K) | When to stay in a two-shot. High |
| q-XoLPmZZl4 | 9:24 | StudioBinder, "Wes Anderson symmetry and editing" (315K) | When identical framing is a choice, not a set. Medium |
| _qMDuDLaY9E | 2:57 | Tim Hodge (TV storyboard artist), "Staging a Conversation" (1.5K views, pro source) | Who the camera is on. Medium |
| -IRHVx5zBD0 | 15:06 | Toniko Pantoja, "How I approach dialogue in animation" (120K) | Few storytelling poses per line. Medium |
| 9fWyVyyxjU4 | 8:06 | Norrschein, "How Anime Cheats During Dialogue" (312 views; flap claim matches -IRHVx5zBD0 01:30) | Still-panel tricks. Low |
| sQvjD2-p98U | 7:04 | Vox, "Why so many sitcoms look the same" (2.2M) | One point: the three-camera template. Low |
| iIDFVykj1nY | 1:26 | Bob's Burgers, Teddy and Bob argue at the counter (fan clip, 286K) | Animated sitcom argument, cut list. High |
| -16MSVYupSs | 1:03 | King of the Hill, "LOSER!" (Hank and Peggy, fan clip, 506K) | Animated couple fight, cut list. High |
| L8ZDFtUAkmw | 1:50 | Modern Family 1x14, Claire gets angry at her family (fan clip, 151K) | Mother's rant and family reaction. High |
| HhrbbYD5ScI | 2:24 | Brooklyn Nine-Nine, "The Confession" (official, 5.1M) | Two-person exchange with bystander reactions. Medium |

Video watched as frames: 3FOzD4Sfgag, 5UE3jz_O_EM, FobYdp19LR0, 9fWyVyyxjU4 and the four scene clips (cut times
from ffmpeg scene detection, checked against 1 to 2 fps sheets; B99 per-shot sheet only). Videos and frames were deleted after the notes
(heavy media stays out of git); captions are kept.

## Rules

### A. Two-shot or singles

1. **Decide what the scene is about before picking shots: are these two together or apart, and when does that
   change?** (mn2Dcy-NDTw 04:00; _qMDuDLaY9E 00:40, "what is its mood and how does that mood change"). Shot choice
   follows the answer, not who is talking. For us: write one line per scene ("together in body, apart in
   opinion; she wins") on the storyboard before any panel is briefed.
2. **The sustained two-shot is the chemistry shot**: both performers play off each other and it cannot be faked in
   the edit (mn2Dcy-NDTw 03:10); it also runs pages of dialogue from one setup (02:40). Its cost: no way to speed
   the scene up (02:00). For us: one two-shot panel can carry setup and reply with the flap switching mouths, but
   only while the joke lives in both bodies (a touch, a tug). [obs] In 9:16, two adults side by side at half
   height burn the whole width; stack them in depth instead, as Wright does (frames 3FOzD4Sfgag 05:38 to 05:42:
   Pegg front and frontal, Frost behind his shoulder deadpan; the reverse is two detectives stacked the same way).
3. **Singles from inside the conversation, wide enough to read the place** (5UE3jz_O_EM 01:10, 03:50). Frames
   01:08 to 01:27: each single puts the person at about half the frame height, slightly off centre, eyeline near
   the lens, with desk, flag, fan or shelves readable behind; shot and reverse match in size but have different
   backgrounds. This is our half-frame rule seen working. For us: Beta's single shows the shop behind him (racks,
   customers), never a blank wall or a counter strip.
4. **Allies share a frame, the odd one out gets a single.** Frames 5UE3jz_O_EM 05:13 to 05:18: Walter and the Dude
   sit in one two-shot, the silent kid gets his own held single; the frame layout tells you who is outnumbered.
   (Frame reading, not a caption claim.) For us: Mummy plus shopkeeper in one panel against Beta alone is "he
   has already lost" without a word.
5. **Mirror over-the-shoulders are a compositional jump cut.** Shot after shot with the same composition, or OTS
   then reverse OTS every line, "feels like the shot really hasn't changed" (FobYdp19LR0 05:20 to 06:10; boards at
   05:47 to 05:59). Fix: swap one side for a profile, a single or a wide. **The Anderson exception** (q-XoLPmZZl4
   02:00 to 03:00, 07:10): frontal identical compositions work when the viewer is meant to compare two people,
   and his patterns repeat then break once (one title card held double). Discriminator for us: identical framing
   is allowed only on purpose, for a comparison or a callback, and broken at the punch; otherwise it is a set.

### B. Setup and punch

6. **Setup where both are visible; punch on its own picture, often an insert.** Frames 3FOzD4Sfgag 03:00 to 03:20,
   the "boring" version: one static group medium held about 15 s while the joke is talked. Wright's version
   (03:23 to 03:37): OTS, reverse, then extreme-close inserts of the tap labelled DIET / WATER and the glass
   filling, then a frontal deadpan single held about 2 s, then a wide of the table. The pictures tell the joke.
   For us: we cannot punch into faces (half-frame rule), so the punch gets a new panel: an insert of a hand or
   prop (not a face) or a cut to a different size or angle. One idea per panel.
7. **Things entering or leaving a held frame are funny** (3FOzD4Sfgag 03:40, 05:10, 05:20). Frames: a phone thrust
   in from off screen beside a held single (05:15), a cake plate entering frame left into a frontal single
   (05:24), Django's frame held after he goes (04:01), a policeman walking off into depth while the frame waits
   (05:34). For us: the cheapest gag with still panels. Hold the panel; slide a separately drawn hand, prop or
   bag in from the edge (an overlay, not a camera move); or cut to the same background with the person gone.
8. **The one move can be the joke: zoom, pan or crane as a reveal** (3FOzD4Sfgag 04:00 to 04:40). Frames 04:12 to
   04:19: a car two-shot zooms in to one face, then a cut to the father's reaction single. For us: our single
   move per scene goes on the punch or the reveal (pan or pull to show who else heard), never as drift under the
   setup. Pushes stay at or under 1.1x, so a reveal pull or pan is the stronger tool for us.

### C. Reactions: who, and how to hold

9. **Camera on the listener when the listener is the story.** Putting the camera on whoever talks is a pitfall even
   for seasoned board artists (_qMDuDLaY9E 01:00); during a breakup speech the listener is "the bigger part of
   the story"; a waiter overhearing can be bigger still (01:30). Cutting on every new speaker or action makes a
   scene hectic with "no pause" (FobYdp19LR0 04:10 to 04:50). For us: a line may play over the other face; cut
   because the story moved, not because the speaker changed. [obs] Lip flap then stops; the face needs its
   reaction drawn in (brows, mouth set).
10. **Fill a pause with business, not a frozen face.** 5UE3jz_O_EM 04:30 to 05:15, frames 04:46 to 05:13: the badly
    directed pause is a static frontal two-shot where nothing happens for about 8 s; the Coens' pause is
    "Cigarette?": the same kind of two-shot, but a cigarette is offered, lit and smoked through it, then a 3 s cut
    to the listener. The rhythm "is actually nonverbal" (04:30). For us: a silent beat is one drawn pose swap
    (she smooths the cloth, he looks down at his stomach), never the speaking panel with the flap stopped. Hold
    lengths: `../filmmaking-shorts.md` section 2.
11. **End on the silent listener, held.** Frames 5UE3jz_O_EM 01:23 to 01:27: the Dude's single held about 4 s with
    almost no motion; 05:15 to 05:18 the kid who says nothing gets the held single. For us: the "he has nothing"
    button is his single, no flap, blink and eyes only, plus one thing that enters frame (rule 7).

### D. Variety without noise

12. **Vary size, angle and depth plane with a reason.** FobYdp19LR0 06:30 to 07:20; boards at 06:40 to 06:58 show
    our exact failure: robber and clerk each framed waist-level behind the same counter and register, shot after
    shot ("overuse of similar shots / static compositions"). The fix at 07:01: three planes, the clerk's head big
    and cropped by the frame edge in front, the robber mid frame, a cop small in the doorway behind. "If a
    character feels small, make them feel small" (07:00). For us: rotate foregrounds across a scene (a cropped
    shoulder, a rack edge, a mirror frame, nothing) and never the same strip twice running (matches reel-art).
13. **Ground every place once.** An establishing shot is any shot where you can see where everyone is and how far
    apart (FobYdp19LR0 03:00 to 03:40); all mid-shots with no grounding feels claustrophobic. Keep the 180 line
    unless crossing it on purpose (01:40 to 02:30).
14. **Not everything dynamic.** Dutch angles and stylized wides everywhere leave "no resting point"; mix with calm
    mediums (FobYdp19LR0 07:30 to 08:10). The three-camera sitcom (one centre wide, two side singles,
    sQvjD2-p98U 03:10) is the opposite failure: every show "looks the same" (05:40). For us: the sitcom template
    is a fine backbone for setup lines; break it at the punch.

### E. Cheap staging with few drawings

15. **Few storytelling poses per line.** Find the key words, set 3 to 4 "golden poses" for the idea, and a key pose
    before and after each sentence, so the performance stays contained (-IRHVx5zBD0 04:20, 06:20 to 08:20).
    Anime-style flap (a few mouths, not matched) is a valid budget choice (01:30). For us: one panel per line, at
    most one pose swap on the key word; the swap is a cut to a new drawing, never a warp.
16. **Anime's still-panel kit** (9fWyVyyxjU4): only the mouth moves, the voice carries it (01:00, 05:00); swap the
    background to a colour field on a strong feeling (06:00; frames 01:01 to 01:03, a held face over a swirling
    pattern); pan through the environment over long talk (06:40); snap zoom to the eyes on the climax line
    (07:00). Frames 01:03 to 01:07: four faces in profile stacked in one panel react together for 4 s with only
    mouths moving. For us: the stacked line-up and the environment pan fit. The snap zoom breaks the half-frame
    rule (use an insert cut instead). A colour-field background drops the room; GUESS, one beat per reel at most.

### F. Real scenes, cut by cut (times in seconds; W wide, 2S two-shot, S single, I insert)

Cut times come from automatic scene detection; same-background cuts can merge, so lists are accurate to about
one shot. Bob's Burgers sums to the clip length; the King of the Hill list is about 6 s short (a merged shot).


- **Bob's Burgers, 86 s, 20 shots, only 3 setups plus 1:** I hands and burger 1.7 · W three-shot (Teddy and a
  customer left, Bob behind the counter right, all about half frame height) 13.7 · then 2S (Teddy front, the
  customer stacked behind his shoulder, silent and deadpan) and Bob S alternate: 1.5, 0.6, 4.3, 4.9, 0.8, 1.4,
  1.7 · W 12.1 (Bob grabs the phone: physical, so wide) · 2S/S 3.7, 1.6, 2.2, 1.5 · W 9.3 (the bill) · 2S 2.0,
  Bob S pointing "get out" 1.0, 2S 3.1 · **a new angle never used before**, frontal wide from the stools, 19.1,
  holding the apology and the last joke. Bob's singles are always shorter (0.6 to 2.2) than Teddy's.
- **King of the Hill, 63 s, 15 shots:** W two-shot full figure (Peggy on the sofa, Hank in his chair) 5.8, she
  collapses in the wide · Hank S 1.4 · W 5.8 · Peggy S 5.4 · Hank S 7.0 · tight 2S, Peggy front, Hank behind
  her shoulder pointing at her face, 6.4 · Hank S pointing at camera 2.8 · W 12.5 · Hank S 2.2 · Peggy S 3.3 ·
  W, Hank walks out of frame 2.3 · **new angle: from inside the fridge** as he takes a beer, 2.3 (the button).
- **Modern Family, mother's rant, first 36 s:** handheld follow as Claire comes in 3.8 · reverse on the kids,
  her shoulder cropped in the foreground, 5.4 · Claire medium-wide head to knees, kids' backs cropped in the
  foreground, 7.8 (the rant) · family reverse 3.1 · she storms off, grabs her bag, exits; the **empty door is
  held about 1 s** · family group shot held 7.5, nobody moves ("mom was crazy, I'm scared") · black.
  Every shot has a different person cropped in the foreground; none has furniture across the bottom.
- **Brooklyn Nine-Nine, 144 s, 54 shots:** opens in wides for geography (0 to 9) · then singles of Jake, the
  suspect and his silent lawyer, 0.8 to 4.4 each; the lawyer's single (about 1 s, four times) is pure reaction
  punctuation · photo inserts at each reveal · the twist confession is the longest hold of the scene, an OTS
  on the suspect, 17.2 · button: a bystander (Holt) single, "oh damn", 1.1 to 2.0, repeated as a callback.

17. **Reuse 3 or 4 setups for a whole argument and save one new angle for the button.** Both animated scenes do
    it (Bob's Burgers stools wide, King of the Hill fridge). For us: per scene, draw a wide, one stacked 2S and
    one single, reuse them; the last panel is an angle the scene has not shown.
18. **Physical business returns to the wide; words go to singles; the longest hold is the turn.** Wide at the
    phone grab and the collapse; singles of 0.6 to 2.2 s while it escalates; 12 to 17 s holds only for the
    setup wide or the twist. For us: our lines are 2 to 4 s, so a single per line is already the escalation pace.
19. **The silent partner rides in the speaker's frame.** Bob's Burgers 2S and King of the Hill tight 2S stack a
    silent listener behind the speaker, so every line also carries a reaction. B99 does it with a cutaway
    single instead. For us: the cheapest reaction is drawn into the speaking panel, no extra cut.

## Gaps

- No tutorial gives a rule for how long to hold a reaction after a punchline. The scenes give samples only:
  bystander single 1.1 to 2.0 s (B99), silent cutaway about 1 s (B99), group hold after an exit 7.5 s (Modern
  Family). Our rule stays in `../filmmaking-shorts.md`.
- No source says when an OTS beats a clean single; Toniko only says repeated mirror OTS is a jump cut.
- Animated sitcoms are covered only by two fan clips (section F), with no maker explaining the choices.
  Follow-ups: Mission Hill full animatic (tKTGTyxdsoU); the Peter Pan Hook and Smee scene Hodge assigns
  (_qMDuDLaY9E 02:00), watched sound off. No anime comedy scene was cut-listed.
- Nothing on 9:16. Depth stacking for two-shots is our reading of 16:9 frames, untested in a reel.

## Worked example: kurta shop, four panels

Scene line (rule 1): together in body (she has her hands on him), apart in opinion; she wins without noticing.
Shop busy: racks, mirrors, other customers in the background of every panel, different foreground each time.

| # | Panel | Line | Why |
|---|---|---|---|
| 1 | Depth two-shot (rule 19), medium-wide, three-quarter: Beta front in the new kurta, Mummy just behind his shoulder pinching the seam; trial mirror and racks behind. Foreground: nothing. | MUMMY: "Abhi bada lag raha hai. Diwali tak fit ho jayega." (flap on her) | The tug is physical, so both bodies are in frame (rules 2, 13). Grounds the shop. |
| 2 | Beta single, frontal, medium-wide, hand on stomach, flat face. Foreground: edge of a hanging kurta cropped at the frame side. Customers behind. | BETA: "Mummy, main ab lamba nahi ho raha. Bas phail raha hoon." (flap on him, no sticker on the line) | Deadpan plays as a still, frontal single (rules 3, 6). Not a mirror of panel 1 (rule 5). |
| 3 | Mummy single, three-quarter from the other side, brighter, hands open, delighted. Foreground: shoulder of Beta cropped at the bottom corner. | MUMMY: "Toh phailo na! Fit ho jayega." | His line set up hers; cut to the person the story moved to (rule 9). New angle, new foreground (rule 12). |
| 4 | Beta single again, starting framing already at or under half frame, ideally with the shopkeeper behind him, already folding the kurta. The scene's one move: slow pull out from Beta to reveal the shopkeeper; at the end the packed bag enters the frame from the side (overlay). Blink and eyes only, no flap, about 1.5 to 2 s. | (pause, he has nothing) | **Button choice:** his held face plus the bag entering, not her face and not a sticker. His defeat is the joke and the bag says "deal done" without a word (rules 4, 7, 8, 11). The pull ends on a framing the scene has not shown (rule 17). The shopkeeper on her side makes it two against one. |

Not done on purpose: no cut on every line inside panel 1, no OTS/OTS pair, no snap zoom on "phailo", no counter
strip across any panel, no sticker on top of Mummy's punch (hat on a hat, sound notes rule 4).
