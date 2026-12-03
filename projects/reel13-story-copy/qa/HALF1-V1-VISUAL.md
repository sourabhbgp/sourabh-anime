# First half v1: visual QA (independent VISUAL reviewer, 2026-12-02)

Render: `media/half1/HALF1-v1.mp4` (80.0 s, 1080x1920, 30 fps, 2400 frames). Layout: Scene 1 0.0-28.0, day-two
transition 28.0-29.0, Scene 2 29.0-55.5, Scene 3 55.5-80.0 (Scene 3 shot starts: 01 55.5, 02 59.2, 03 62.25, 04 68.6,
05 72.75, 06 74.55, 07 77.0). All times below are HALF time; Scene 3 time = half - 55.5.

Method: every frame extracted; a frame-to-frame change scan over all 2400 frames (every cut, dissolve, drawing change,
pop); contact sheets at 1 s (Scenes 1, 2) and 0.75 s (Scene 3); mouth strips every 2nd frame for every line in Scenes 2
and 3 with the voice stem level (`media/half1/stems/HALF1-voice.wav`) on each cell; full-size crops of every face, eye
and hand beat; phone-size downscales (1080 to 300 wide) of the key emotional frames; 12-frame averages of every fan
(a still part stays sharp in the average); camera push measured per Scene 3 shot by scale matching; reference sheets
`s3anim/refsheets/ref-01/03/07.jpg`. Scene 1 is the approved v4 plus overlays only (`HALF1-MOTION-NOTES.md`): I checked
its overlays, fans, rain and joins, not its approved drawings again.

## Issues, ranked

| # | Time | Problem | Where in frame | Exact fix | Who |
|---|---|---|---|---|---|
| 1 | 68.6-72.75 (S3-04) | **The key beat does not read at phone size.** At full size the boy's lower lids are wet (good), but downscaled to phone width the water is a faint glint: on "Koi baat nahi" he reads as worried, and on "Achha tha. Sach mein." (71.1-72.6) he reads as a genuinely happy boy with a big open grin. The whole point of Scene 3 (his voice is happy, his eyes are crying, she cannot see it) is lost for a first-time viewer. | both eyes, centre | Strengthen the tears on 04a and 04b only (dry everywhere else, no red under the eyes): a thicker bright water line along both lower lids, a second small catch light on the pooled water, the lower lashes clumped wet, and on 04b one small tear sitting on the lower lid of the picture-left eye (not falling). Keep the grin shapes smaller (closed or half-open smile, mouth no wider than now minus about 30 percent) so the eyes win at phone size (mixed feelings: the smile wins unless it is small). Check at 1/4 scale before showing. | drawing |
| 2 | 70.45-71.0 (S3-04, scene 14.95-15.5) | **Smile with closed eyes reads content, not forced.** The eyes close at 70.45 and the smile is already on the mouth at 70.53 while they are shut; at phone size this is a happy, peaceful face (eyes-open-laughing rule). The plan is: he swallows, closes his eyes, THEN smiles for her. | eyes and mouth | Keep the mouth flat or pressed while the eyes are closed (70.45-70.95), add a small throat/chin move for the swallow; the smile starts only as the eyes reopen wet at about 71.0 (2 to 3 in-betweens of the mouth corners). | drawing |
| 3 | 74.55-76.97 (S3-06) | **Gold eye on the wrong side of the face.** In S3-06 the boy faces picture right in profile, so the visible eye is his RIGHT eye, which must be GOLD (sheet `S0-boy.png`; S3-05 just before shows that same near eye gold). Here it is BROWN in every frame. A viewer sees gold in 05 and brown on the same side in the next shot. | boy's eye, left third | Recolour the iris of the visible eye gold (same gold as S3-05 / S0-boy) in every S3-06 eye drawing (open, lowered at 76.4, closing at 76.6). Iris recolour only, nothing else changes. | drawing |
| 4 | 73.65-74.4 (S3-05) | **Lip sync stops mid-line.** "Thank you, Mummy" runs 73.4-74.4; the mouth opens only on "Thank" (73.40-73.67, a small O) and then stays a thin closed line for "you, Mummy" with the voice on. At phone size he says one syllable. | boy mouth, left | Chart the syllables on the boy stem (scene 17.90-18.90) and add opens at "you" (about 73.75), "Mu-" (about 74.0, closed on the m's at 73.95 and 74.15), "-mmy" (about 74.25); 0 to 1 frame lead, his own mouth style, closed from 74.40. | drawing |
| 5 | 74.55-75.0 (S3-06) | **The touch is rushed.** Her hand comes from out of frame to his cheek in about 0.4 s (3 drawings: 74.63 edge, 74.73, 74.83, on the cheek by 75.0). The reference beat is "she reaches out and FINDS his cheek by touch"; ours is a grab. This is the tenderest moment of the half and the brief asks whether Scene 3 now feels rushed: here it does. | her hand, centre left | Give the reach about 1.0 s: hand enters lower, rises slowly, fingertips touch his jaw first, then the palm settles on the cheek (5 to 6 drawings, hand-action method on the locked plate). Needs about +0.6 s on S3-06 (cut to 07 from 77.0 to 77.6); the sound worker moves the bangle clink and "Thank you, beta" by the same amount. | drawing + sound + build |
| 6 | 46.0-48.53 (S2-05) | **Fan has a frozen extra blade.** The original lower blade (pointing down-left toward the camera) was not cut out: three blades spin and a fourth sits still under them. A 12-frame average shows it perfectly sharp. The other seven fan shots are clean (checked the same way). | fan, top centre | Add that blade to the S2-05 fan cut-out mask and fill the ceiling under it (as done for the other fans); re-check with a 12-frame average (the blade must vanish into the blur). | build |
| 7 | 72.75-73.10 (S3-05 start) | First impression of the shot is a heavy-lidded side glance with a slight smirk (a slow blink: half lid 72.87, shut 72.93, half 73.0-73.07). For 0.3 s after the dissolve he reads bored or smug. | boy eyes, left | Start the shot with the eyes open (the 73.13 drawing) and move the blink to after his line (about 74.45) or drop it. | drawing |
| 8 | 77.0-80.0 (S3-07, scene 22.7) | Door squeak at 78.2 ("he pulls the door as he leaves") but no door moves on screen: the door panel at the left edge is still. Also a missed strong last image. | left door panel | Swing the door panel in from the left over 78.2 to 79.6 (whole panel slides in front of the view as one layer, no part warp), narrowing the view so Maa stands alone in a shrinking slice of warm light; end before it closes fully. If not, move the squeak off (sound). | build (or sound) |
| 9 | 58.30-58.40 (S3-01) | The boy pops into the doorway in one frame (01a to 01b plate swap) after the door has already started opening empty. Reference: he is revealed by the door opening. | doorway, left | Make the door opening and the boy one move: reveal him behind the opening door (matte the door panel over him for 4 to 6 frames), or a 4-frame dissolve 01a to 01b timed with the squeak at 58.0. | build |
| 10 | 32.07-33.87 (S2-02) | Bully lip sync loose: "teri" (32.06-32.30) has a closed smile, and inside "phir koyla bhej diya" several frames are thin slits that read closed on a phone (32.93-33.13, 33.53-33.67). Mouth opens do happen, so it is WEAK, not broken. | bully mouth | Put a medium open shape on "te-" 32.07 and "-ri" 32.20; replace the slit drawings at 32.93-33.13 and 33.53-33.67 with the medium open shape from 33.27. | drawing |
| 11 | 34.07-36.20 (S2-03) | KID2 opens late at each phrase start: "Oye" opens 34.17 (voice 34.07), "dekho" first syllable 34.83-35.03 closed grin, "Iska" 35.77-35.90 closed grin, then opens. About 3 to 6 frames late each time. | KID2 mouth | Move each phrase's first open shape 3 frames earlier (34.07, 34.97, 35.77). | drawing |
| 12 | 60.5-62.1 (S3-02) | Maa's "Le beta, tera tiffin" is almost all a thin parted line; only two clear opens (61.13-61.20, 61.73-61.80). At phone size the mouth barely moves on a 1.6 s line. | Maa mouth, upper right | Add a medium open on "Le" (60.53), "be-" (60.75), "te-" (61.0); keep the soft smile corners. | drawing |
| 13 | 62.6-68.45 (S3-03) | The pasted open mouths are glossy red with a white lip highlight; the closed plate lips are matte pink. Each open flashes a lipstick look ("poor and matte"). | Maa mouth | Match the open set to the plate lips: same matte pink, remove the white gloss highlight, lips a touch thinner. | drawing |
| 14 | 49.0-55.2 (S2-06) | Eye side, by the same rule as #3: he faces picture LEFT in profile, so the visible eye is his LEFT eye, which should be BROWN; it is gold (the S2 motion plan assumed the visible eye was his right). No neighbouring shot shows the same side, so few viewers will catch it. | boy eye, centre left | Sourabh's call: recolour that iris brown in the S2-06 eye drawings, or accept. Do not touch it without his yes (S2 is approved). | drawing (if yes) |
| 15 | 54.0-55.2 (S2-06) | A wet drop sits on his lower lid (planned welling). The round's standard says tears only in Scene 3 shot 04. If that is reel-wide, this breaks it; if it meant Scene 3 only, it passes. | boy eye | Ask Sourabh; if reel-wide, drop the second welling stage (keep the brighter catch light only). | drawing (if yes) |
| 16 | 48.47-48.63 (S2-05 to 06), 72.73-72.80 (S3-04 to 05), 62.23-62.30 (S3-02 to 03), 31.20, 36.20, 44.27 | Short dissolves between two different-size faces leave a visible double face for 3 to 5 frames: worst at 48.5 (two heads of the same boy, about 5 frames) and 72.75 (a pair of giant eyes floating over the tiffin bundle). His standing preference is soft joins, so keep dissolves, but shorter where faces overlap. | centre | 48.53: 3 frames instead of about 6. 72.75 and 62.25: 2 frames, or dissolve through a darker frame. Leave the others. | build |
| 17 | 62.25-68.6 (S3-03) | Prop continuity: in S3-02 she holds the tiffin bundle out; in S3-03 both hands wring her pallu at her chest, no bundle; in S3-05 she hands it over. Minor (a close shot, hands at the bottom), and the wringing is good body language. | hands, bottom | Accept, or let the bundle's red check show at the bottom edge between her forearms. Low. | drawing (optional) |
| 18 | 36.2-44.27 (S2-04) | The two fans in the 8 s high wide stay still (deliberate, notes), while every other classroom shot has them turning. The big near fan is a large shape at the top of the longest shot. | top left | Optional: a soft spinning-blur ellipse over the near fan's blades (no redraw), or crop the push so less of it shows. Low. | build (optional) |

## Checks that passed

- **Maa's hand on the cheek (S3-06):** palm on his right cheek, fingers behind the jaw to the ear, thumb on the cheekbone,
  wrist and bangles right, one arm joined to her shoulder; the far arm hangs with its own bangles. Reads tender at phone
  size. Her forearm mark is the same in S3-03 and S3-06 (consistent). Only the timing of the reach (#5) is wrong.
- **Hands at full size:** S2-05 bite, piece down, lid lifted from the left and pressed (44.6 to 48.0); S3-02 bundle;
  S3-03 hands on the pallu; S3-05 handover (his right hand near, left hand far, her palms under): no extra or fused
  fingers, nothing floating, no paste box seen.
- **Maa:** one steady sad face through S3-03, cloudy milky eyes read instantly at phone size, eyes lower into shame at
  65.5 through a blink (no pop), "Maaf karna beta / kal bhi jal gaya tha na" and both phrases after 66.0 open and close
  on the syllables and close in every breath. Her cloudy eyes land; that half of Scene 3 works.
- **S3-04 mouth:** opens on "Koi baat nahi, Mummy", "Achha tha", "Sach mein", closed in the held beat and after.
  S3-06 "Thank you, beta" in sync; the boy's mouth stays shut under her line. Only the speaker moves everywhere checked.
- **Gold eye on the picture left** in every frontal and three-quarter shot of the boy (S1, S2-02, S2-05, S3-04, S3-05).
- **Overlays:** rain only on glass and in the door/window openings (S1-03 and S3-04 checked next to his hair: clean);
  drops and sill splashes in S2-06 only on bars and sill; fans in S1-02, 04, 05, 07, S2-02, 03, 06 spin whole (12-frame
  averages show no still blade); cloud light and dust do not flicker (largest change under 2.5 grey levels outside cuts).
- **Camera:** every Scene 3 shot pushes (measured 1.2 to 2.5 percent a second, smallest on Maa's close, the touch the
  biggest); no part warp anywhere: every inner-shot change map shows the whole frame moving with the push.
- **No face drift, no ghost mouths, no paste boxes** inside any shot: the 03a/03b and 04a/04b swaps change only eyes,
  brows and mouth on a locked head.
- **Joins:** S1 fade 27.6-28.0, day-two empty classroom 28.1-28.9 dissolving into S2-01, white flash 55.2-55.5 into the
  dark kitchen: all clean, no black or frozen frames. S2-01 lid on twos, readable.
- **Story read:** bullied for burnt food (S1), again and publicly (S2), then the kitchen: the white eyes in S3-02 and
  "Meri aankhein" explain why the food burns. Clear without words. Poor and matte holds in both places (except #13).

## Scene 3 pace (his question)

Maa's half (59.2 to 68.6) flows and lands: the 6.35 s close is enough for her eyes and the shame. The boy's half (68.6 to
77.0) now feels rushed: the forced smile has 0.3 s before "Achha tha", the handover is 1.8 s and the touch is a 0.4 s grab.
Add back about 1.1 s in two places only: +0.5 s on 04b before "Achha tha" (so the wet eyes and the smile can be seen
together), +0.6 s on the reach in S3-06 (#5). No long pauses return; the scene stays about 25.6 s.

## Top fixes in order

1. S3-04: tears that read at phone size, smaller forced smile; mouth flat while the eyes are shut, smile as they reopen (#1, #2).
2. S3-06: gold iris on the visible right eye (#3).
3. S3-05: lip sync through "you, Mummy"; open eyes at the start (#4, #7).
4. S3-06: a slow 1 s reach that finds his cheek (+0.6 s, sound moves with it) (#5).
5. S2-05: remove the frozen fan blade (#6).
6. S3-07 door swing on the squeak; S3-01 boy revealed by the door, not popped (#8, #9).
7. Lip sync polish: S2-02 bully, S2-03 KID2, S3-02 Maa; matte the S3-03 open mouths (#10 to #13).
8. Ask Sourabh: S2-06 eye colour and the S2-06 welling drop (#14, #15).

## Score

**6.5 / 10.** A first-time viewer stays: Scenes 1 and 2 are strong and alive, and Maa's cloudy eyes hit hard. But the
payoff, a boy smiling with his voice while his eyes cry, reads as a happy boy on a phone, and the touch that should
close the half is a quick grab. Sourabh would send it back for #1 to #5. With those fixed I expect 8 or more.
