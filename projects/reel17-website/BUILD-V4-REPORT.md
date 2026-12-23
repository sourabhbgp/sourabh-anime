**Verdict:** v4 is ready. All five paint repairs are in, including the relaxed hand, which came out right the first time. Audio, timing, staging, camera and bar are unchanged. My own check, from frames and measurements: I cannot hear it or watch it at speed.
**Files:** `build/reel17-v4.mp4` (16 Mbps), `build/reel17-v4-post.mp4` (6 Mbps, for posting), `build/reel17-v4-nowatermark.mp4`. v1, v2 and v3 untouched (checksums match).
**Worst weakness:** not new: the turn to the desk before the tap is still quick (306 to 317, 0.4 s), because the tap sound is locked. A tiny yellow tick, a few pixels, also remains beside his hair on picture left; it is in the approved front drawing.
**BUILD4 done**

## Repairs
| Point | Frames | What was wrong | Now |
|---|---|---|---|
| 1 Neck and chin | 330 to 375 | the face and mouth overlays were cut for the front pose and brought a blurred strip of the old neck with them. The drawings underneath were clean | the overlays now stop inside the jaw. Solid black neck and chin lines, no blur into the wall |
| 2 Knee | 597 to 599 | the pose slides in by 3, 2, 1 px there and the knee extension did not follow | it follows the slide. No line, no straight cut |
| 3 Sleeve and elbow | 593 to 594 | my last repair tore the shadow and cut the crease | redone from the clean drawing: smooth shadow, whole crease, mustard inside the cuff |
| 4 Smile | 326 to 329 | straight mouth | small closed smile, like 309 to 311. The first turn (127 to 129) keeps its straight mouth |
| 5 Raised hand | 315 to 316 | claw-like hand, thumb up | relaxed left hand, palm down, halfway between 313 and 317. The first turn (124 to 125) keeps the old drawing |

Images: 1 call, for the hand. Everything else by hand. Weekly Codex limit at 21 %.

## v4 against v3, all 684 frames
| Test | Result |
|---|---|
| Drawings or drawing instructions changed | only 315 to 316, 326 to 375, 593 to 594, and the knee on 597 to 599 |
| Master, bit for bit | identical outside 289 to 377 and 576 to 605, the two stretches I rendered again |
| Inside those stretches | the listed frames change by 22 to 227 levels in the strongest 12 px block. All others by at most 7, which is video compression |
| Final files | encoded again, so the listed changes plus small compression differences on other frames |

## Checks on the final files
| Check | Result |
|---|---|
| Frames, length, size | 684, 22.80 s, 1080 x 1920, in all three |
| Sound | identical to v3, bit for bit, in all three. -14.0 LUFS, peak -1.8 dB |
| Black or frozen | none |
| Flashing | `flicker_scan.py`: 0. `qa.py` still marks 664, as in v2 and v3: his arm and the lamp pass close to the camera |
| Loop | frames 683 and 0 are the same as in v3, which passed |
| Changed frames | each one looked at: jaw and neck on every frame 330 to 376 at full size, the others as larger crops |

## To know
- Rebuild the drawings from the repo root: `board/work/fix4/build4.py` (after `fix3/build3.py`), then `him/timeline.py`. Then from this folder render `build/work/all.sh build/work/master-v4.mp4 0 684` and run `build/work/py.sh build/work/finish.py 430:228:7:9`.
- Changed: `render.py` (knee), `finish.py` (now v4), `him/timeline.py`, `him/frames.json`. The round 3 versions are kept in `board/work/fix4/`, with the comparison script `compare.py`.
- `board/work/him/preview-r3.mp4` is from before these repairs. Use v4.

Nothing committed. Audio and approved references untouched.
