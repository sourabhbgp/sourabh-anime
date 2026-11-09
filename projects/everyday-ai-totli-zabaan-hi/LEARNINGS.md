# Reel eight learnings

## 2026-11-04 session
- Too many frames kill emotion: sad faces need few frames, long holds, slow changes; in-betweens are for hand actions. Fast half-second face swaps looked instant.
- A face must be big and at full colour to read: a grade dimmed his favourite face, and a 25% zoom was not enough. Compare the render to the source picture.
- 2x2 cells lower quality on main frames. Single full images for main story frames.
- Plan pace from what a viewer must understand, not from a seconds budget: my 1 s shots made a whole scene unreadable.
- A sick hand trembles in the fingers while reaching; the whole hand sliding is wrong. A glass sits between thumb and fingers.
- Sounds must match pictures: door close sound on an open door was caught at once.
- Crossfades between different poses double a face or hand: use same-plate crossfades, a held cut, or a slow dark fade; repeated fast dark dips pulse.
- ChatGPT reframes or squeezes when told to fit an object (bed halved to show the box). Show what is hidden by eyeline: a point-of-view shot worked better.
- Art agent rejected the best face as the wrong cell: anything the agent discards should be looked at by me.
- A sleeve-protect mask ate her lip line: inspect mouths at the final zoom level.

## 2026-11-05 session (Scenes 4 and 5)
- A director QA before generation caught faults that would have cost images: wrong uploads, a free socket beside the charger, a tear on the far cheek.
- A body part under cloth with no context does not read: the feet under a blanket became pink shapes. Bare feet plus her head in frame read at once. A blanket over the pillow with no head looked like a covered body.
- His simplification (tablet already in hand, no tilt, no jug) removed more risk than any review did.
- Crossfading two differently drawn faces doubles them; drawn in-between plates on twos fixed a head turn inside a close, and a dark dip only made a flicker.
- Steel glass cannot show empty from the side: only a steep view does.

## 2026-11-05 afternoon (Scene 4 rebuilt)
- ChatGPT given the story and no direction found a flow our long plans lost: her face in the same frame as each failure. Facts are not direction: leave out the camera, state every story fact (which arm is dead, what is on the tray).
- It repeats faces at the emotional peak and has no sense of hold: story flow from ChatGPT, holds and peak from us.
- Three hands came from the story, not the model: one hand had to do two jobs. One action per hand per beat fixed it.
- Corrections in a chat did not fix hands; fresh chats with better facts did.
- Do not dictate an expression ("eyes wider" read as shock). Describe the moment and let ChatGPT choose among four.
- "Closer" in a brief became a 1.76x push and broke half-frame: give numbers, and check briefs against the saved rules.

## 2026-11-05 to 06: Scenes 4 fine tune to the end of the film
- He rates the half built with one chat per scene, single frames, API director, audio first, and per-cut pacing as A; the older half as B.
- ChatGPT as director was rejected for the ending; an independent API director with the skill and story only reached the best beat (he nearly leaves again) and the same payoff line on its own.
- Tape plays inside the camcorder, zoomed until only a strip of bezel shows: better than full screen and better than a small screen.
- The reversal is the film's meaning: she understood his broken word, he could not understand hers. A setup line was not needed.
- A 2 year old does not speak: a real CC0 baby recording beat any voice. "No pause" means re-take, not trim.
- Not every cut is slow: fast on action and his world, slow only for time and feeling, out of a still frame. Slow fades between moving poses ghost.
- Music: audible, 10 to 13 dB under speech level in gaps; never stops after the tape; his party world has no sad music.
- Check story counts before a trim: the "three presses" note was wrong and cost a beat.

## 2026-11-08: image generation without the browser
- Codex CLI's built-in image_gen uses the ChatGPT login and takes reference images as file paths: one command, the file lands on disk, about 50 s.
- Parallel works: 6 at once took 49 s, 12 at once 70 s with no server limit; the 16 GB Mac's RAM is the ceiling (12 = 3.9 GB). Default 6, run only finalized jobs.
- The prompt sets the shape but not the size (~1.6 MP fixed, 4K ignored); there is no model, quality or mask control, and edits are not faster.
- Resuming the same Codex chat edits an image in place (only the asked change), which keeps one chat per scene for fixes.
- The real limit is the plan's weekly quota, not speed: read used_percent before big batches.

## 2026-11-08 night: Scene 1 redo to polish
- He rejected the from-scratch Scene 1 (R1/R2) in favour of the OLD Scene 1 polished: his old shots, faces and finger release were right; the fault was quality (every old frame was a 466x832 2x2 cell blown up 3x) and his hair (reddish curly mop, not the black wavy hair of Scenes 5 to 8).
- Fix that works: redraw each old frame as a full-size Codex frame from the old one as image 1 ("same moment, same faces, only resolution"), camera pulled back a little where needed, then in-between poses as edits of the new key. Faces stayed; drift between edits 0 to 2 px.
- New beats he asked for: his look at the fallen pills then a turn to her (down, mid, at her), and a frame of him touching his earbud for "Haan bhai".
- Mother's face drives the sadness: any hint of hope reads "a little happy" in a sad beat.
- Music "explosion" at the Scene 4 cry means emotionally open and intimate, never drums, percussion or a full orchestra hit (Pathetique pick rejected). Arc: Scene 1 build, Scene 2 more build, Scene 4 the cry.
- Codex resume cannot take both refs and edit_last: drop refs on resumed edits, or edit fresh with the frame as image 1.
- "GIF approach" (named by Sourabh 2026-11-09): ChatGPT Images 2.6 GIF (16 frames) as the motion guide, each frame's moving part redrawn sharp by Codex on our plate and pasted with one fixed mask. Keeps the GIF's natural motion at our quality; ~10 images per move. Lab: lab/gif-test/. Use on request or for complex moves; fold into the anime-motion / reel-art skill at reel close.
- Scene 4 re-staged short (40.5 s, one room) was rejected on 2026-11-09: 'feeling is not coming, the previous was better'. Same lesson as Scene 1: polish the approved scene, do not restage.
- OPEN (Sourabh 2026-11-09): small sound echo at 1:19 in render/s1s2s4-old-J2.mp4 (Scene 4 cry); fix at the end.

## 2026-11-09 session (short version, posted)
- Shorter by cutting whole beats, not trimming: Scene 1 lost the plate push, pill fall, earbud line and all of Scene 2 (43 s to 28 s).
- Her face: one reference (S8-06) for every shot; size and angle change, the face does not.
- Coverage: a different camera angle per emotional beat (height tells the story); action scenes mostly medium/wide; one big face only at the peak. 70% on one zoomed angle was rejected.
- Expression changes: head locked to one base drawing per shot, only eyes/brows/mouth pasted, blinks, about 2 s holds. Whole-head in-betweens popped "like a bulb blinking". A drawn startle (squeeze blink + shoulder jolt) never looked smooth: dropped.
- A camera move must be visible on a phone: a 4.5% zoom over 12 s read as static. Outpaint the canvas to start wider instead of zooming past the approved closeness (director's call).
- Walks: one cut per footstep, each a closer different body part (anime grammar); a still frame under footsteps is wrong; a minor exit needs 1 or 2 drawings, not a walk cycle.
- The ending pull-out: room plate behind window holes on one camera clock (like the opening) instead of dissolves; a blink placed right before the change smooths it.
- CTA: short, Nani-style share/comment/follow, no name, text buttons (not symbols) on each spoken word.
- Music: start sad music at the first helpless beat (the struggle), make sure it sits over the room bed, never let two musics overlap at a scene join.
- QA found what builders missed: wrong (paralysed) arm reaching, button in the wrong hand, a mirrored room, fused legs. Check left/right on every stroke-side shot and every body part.
- API credit hit a Console spending limit mid-session; Claude Code agents took over.
