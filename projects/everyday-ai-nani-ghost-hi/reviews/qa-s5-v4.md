# QA: out/s5-v4.mp4 (hook + S2 v3 + S3/S4 v2 + S5 v4), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Full checklist on S2 (20.80 to 36.70) and S5 (46.00 to 65.99). The hook,
S3 and S4 were spot-checked. Every frame was extracted (f0 to f1978). Evidence comes from per-frame diffs (the whole
render), column and row gradient scans for straight seams, 2x crops of every extension edge, mouth strips, and
`render_s5v4.py` / `render_s2v3.py` read against the frames. The audio is approved and is byte-identical to s5-v3, so
only its sync is judged. Evidence images are in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa5v4/`
(frames in `f/NNNN.jpg`, numbered by render frame).

## 1. Verdict: FAIL

**1 critical, 4 major, 3 minor.** No MISMATCH. The padding work succeeded. No stretched, smeared or mirrored fill
shows anywhere: the gradient scan finds no straight seam in any S5 frame, and the 2x crops of the N5g-ext boundary
(plate x 1440, y 2160), the frame edges, and Y6-ext/Y7-ext are clean. Four v3 criticals are fixed: no two-Mummy
dissolves, no face pop, the creak glow fades, and the diya glow is continuous through the thud. However, the
outpainted S2 plates create a new continuity break at the Y6 to Y7 cut. Also, two v3 majors (the gap column above
the lintel, and the handle pop at the close) were not fixed.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 30.30 (f908 to f909, Y6 to Y7) | **critical** | continuity (room props) | This cut is built so that "only his head turns" (same framing, one push). But Y6-ext and Y7-ext were outpainted separately, so their right sides differ. **The desk chair with the white towel (Y6) disappears** in Y7 and becomes a desk with a dark cloth. The window light on the curtain changes. The hand resting on the blanket at bottom-right changes pose (3 fingers showing, then 4, lower and further right). The room jumps while he only turns his head. Frame: `y67cut.png` (f908, f909), `s2hand.png`. | Use **one** right and bottom extension for both drawings. Composite Y7's figure (head, shoulders, the mouth box) onto Y6-ext's plate, since they register on the same camera, the same way S5 lands everything on N5g-ext. Or outpaint Y7 from Y6-ext (Y6-ext's pixels outside the original, Y7 inside). Check f908 against f909 at 2x: only the head and face change. The towel and chair also appear in hook Y4 (f623), so keep Y6's version. |
| 2 | 57.13 (f1713 to f1714, the reveal) | **major** | jump cut / door continuity | The hard cut N5i to N5j is on the same angle in the middle of the push. **In one frame the leaf jumps about 145 px wider, its handle disappears**, and Mummy changes pose and face (N5i's wide-eyed peek becomes N5j's tired lean with her hand on the leaf). It happens in near-silence (-46 dBFS; her voice starts at f1718), so nothing motivates the cut. It reads as a glitch, not an edit. Frame: `cut1714.png`, `reveal.png`. | Make it a real cut: cut **on her first word (f1718)** straight to the 1.30 framing on her face (a cut-in of at least 1.2x scale), not mid-push on the same size. The gap and pose change then hide in the size change and are motivated by the voice. Or keep N5i through the push and cut to N5j only once the frame is tight on her face (the leaf edge mostly out of frame). |
| 3 | 57.13 to 63.6 (all N5j and N5m frames) | **major** | composite seam (v3 #7 not fixed) | The gap column (`region()`: x 735 to edge+12, y 425 to 1505) still rises about 20 px above the door lintel. It is a flat dark rectangle, its top stepped above the frame's top rail. It shows at normal brightness on f1714 and f1760, and plainly at gamma 2.6. Frame: `gaptop.png`, `door_states.png`. | Clip the gap column to the door opening's real lintel (y about 440 on N5g at the latch side), feather 2 px, and check the bottom against the threshold the same way. Check f1714, f1760 and f1912 at gamma 3. |
| 4 | 63.97 (f1919 to f1920, the close starts) | **major** | door continuity (v3 #8 not fixed) | When `door_slide` takes over from N5m's drawn leaf, **the door handle pops in** in one frame. The panel lines on the leaf also switch. Frame: `close2.png` (f1919, f1920). | Take the leaf for the whole close from one drawing: slide N5m's own leaf (no handle) and switch to N5g's leaf only in the last 3 frames before shut, with a dissolve. Or slide N5g's leaf from the clink (f1910) on, so the handle is already there when the close begins. |
| 5 | 64.0 to 64.3 (f1920 to f1928) | **major** | staging / acting | N5m is a frozen crouch with her arm reaching to the diya. The leaf slides shut **across her extended wrist and hand** (f1926 to f1927): the door closes on her arm, and nobody pulls it. Her other hand is on the leaf edge but does not move. Frame: `close4.png`, `close3.png`. | She must draw her arm back before the leaf closes. Either add one drawn pose (the same crouch, hand back at the leaf edge or rising, made as an edit of the N5m master) shown from about 0.15 s after the clink, then close over that pose. Or start the close only after a hard cut to that pose. Check every close frame: no part of her body is crossed by the leaf edge. |
| 6 | 60.62 to 65.99 | minor | lighting (v3 #11) | N5g-r still has the warm orange rim on his hair and cheek that N5g does not have. Now held to the end, it is on screen for 5 s. Frame: `be.png`. | Grade the rim light down by about half in N5g-r's region. |
| 7 | 34.73 to 35.9 | minor | lip flap (s2 v1 #11, not done) | Y7's lower-lip shadow floats under states 1 and 2. Frame: `y7m.png` (2nd). | As in qa-s2-v1 #11. |
| 8 | 64.0 to 64.3 | minor | light | When the leaf covers the diya (f1925 to f1926), the flame goes out of view, but the floor pool on his side stays nearly as wide as when the diya was in the open gap. It reads acceptably as light under the door. | Optional: narrow the pool by about 30% over the close, so the light under the door is a thinner strip once the door is shut. |

## 3. Fixes from qa-s5-v3, checked

| v3 # | Status in v4 |
|---|---|
| 1 the stretched pad seam | **Fixed.** N5g-ext is drawn content. No straight seam was found in any S5 frame (column and row gradient scan on f1381, 1500, 1720, 1860, 1900, 1978). The boundary at plate x 1440 and y 2160 is invisible at 2x (`seamA.png`, `seamB.png`). The frame edges are clean (`redge.png`, `bedge.png`). |
| 2 the two-Mummy dissolve at the reveal | Fixed (it is now a hard cut, so one face on every frame), but the cut is a jump (#2) |
| 3 the two-Mummy dissolve at the bend | **Fixed.** A hard cut to N5m on the clink (f1910, clink audio f1909, +1 frame) |
| 4 his face popped back to frozen | **Fixed.** N5g-r is held to the end, with no diff spike at f1907 |
| 5 the creak glow switched off | **Fixed.** The feet glow fades from f1637 to f1646 while the wedge comes up (`creak.png`) |
| 6 the diya and pool vanished at the thud | **Fixed.** The pool is continuous from the clink through the close and after. Frame diff under 1.0 at f1931 to f1932. The steady glow sits where she set the diya (`close3.png`) |
| 7 the gap column above the lintel | **Not fixed** (#3) |
| 8 the handle pop at the close start | **Not fixed** (#4) |
| 10 feet centre vs latch | Gone in effect: her glow fades as the door opens |
| 11 the rim light on N5g-r | Not done (#6) |

S2 fixes (qa-s2-v1, v2) still intact: "Calling... Nani" is held on the same phone plate through the ring (24.85 to
26.35). The Y7 cut is on "Beta" (30.30) with no zoom reset. Y8 is capped at the medium mouth (`y8m.png`: closed,
small, medium only). Hand and phone are inside x 940 and y 1500 on Y6/Y7. Y8 and Y5 sit inside their own pixels, with
no stretched fill on any S2 frame.

## 4. Say-see (S2 and S5)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 21.65 to 23.97 | BETA "Nani ka number... teen baje?" | Y8, lip flap, closed in the pause | MATCH |
| 24.45 to 26.35 | tap, ringback | the phone plate: Recents, the Nani row pressed, "Calling... Nani" | MATCH |
| 26.55 to 29.1 | Operator "...switched off." | Y5, phone at his ear | MATCH (planned voice-over) |
| 29.60 to 33.4 | cooker; MUMMY off screen "Beta, utho!..." | Y6 stare; Y7 head turns on "Beta" (30.30), mouth closed | MATCH (#1 at the cut) |
| 34.75 to 35.9 | BETA "Aa raha hoon!" | Y7, lip flap | MATCH |
| 46.0 to 54.57 | steps, clink, silence | N5g, his frozen face; the glow and feet grow under the door | MATCH |
| 54.57 to 55.72 | creak | the leaf eases open, the handle moves with it, the glow fades | MATCH |
| 55.72 to 57.1 | the flame flutter | N5i peeking in the gap | MATCH |
| 57.13 | (no sound) | hard cut to N5j, the door wider | jump (#2) |
| 57.22 to 60.6 | MUMMY "Phone rakho, so jao. ... Kal Diwali hai." | N5j, lip flap (unchanged from v3; `mum.png`) | MATCH |
| 60.62 to 62.9 | breath; BETA "Haan, Mummy." | eased push to his relief face; lip flap opens on the syllables, closed after (`be.png`) | MATCH |
| 63.63 | the clink | cut to N5m, the diya on the threshold (f1910) | MATCH (+1 frame) |
| 64.37 | the thud | shut on f1932 | MATCH (+1 frame); #4, #5 during the close |
| 64.84, 65.44 | steps away | the steady glow under the door, his relief face | MATCH |

## 5. SFX

The audio is unchanged from v3 (identical samples), and the picture cues hold: the creak at f1638 opens the leaf
(+1 frame), the clink at f1909 cuts to N5m at f1910 (+1), and the thud at f1931 shuts the door at f1932 (+1). The
cooker and Mummy are off screen, as in S2 v2. No new SFX.

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 65.986 s, 1979 frames.
- blackdetect, freezedetect, silencedetect (-45 dB, 1 s): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (f108 to 111, 150 to 153, 298 to 299), all in the passed
  hook, unchanged.
- ebur128: -14.6 LUFS integrated, true peak -1.4 dBTP.
- check_framing.py: ok.
- Hook (0 to 20.8) and S3/S4 (36.7 to 46.0) are identical to s5-v3 (PSNR inf), so they stay as passed.
- Frame diffs over 1.0 in S5: only the camera moves (f1700 to 1725, f1820 to 1838, f1888 to 1906) and the cut at
  f1910. The f1714 cut shows as 5.5, hidden inside the push (#2). No pop at f1907 or f1932.
- Not done: QuickTime playback end to end and listening on a phone.

## 7. What is good (keep)

- N5g-ext: the outpainted plate has no visible boundary at full size. The bed, pillow, blanket and his shoulder read
  as one drawing. This is the right method. Use the same method for S2 (#1).
- The creak: the leaf with its handle eases open while her glow fades into the latch wedge.
- The threshold diya: the hard cut on the clink, and the pool and glow continuous through the shut and after. It is a
  good last image.
- His relief face held to the end, and the eased push onto his face for "Haan, Mummy".
- The S2 phone plate and both S2 lip flaps.
