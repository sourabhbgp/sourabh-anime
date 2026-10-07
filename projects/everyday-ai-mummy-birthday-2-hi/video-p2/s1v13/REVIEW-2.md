# S1 v13 draft 5: review 2 (strict, fresh eyes)

File: `render/s1v13-draft5.mp4` (15.33 s, 1080 x 1920, 30 fps). Every frame pulled from 6.50 to 9.50 (frames 195 to
284), 4 fps elsewhere, full-size face, hand and mouth crops. Audio: 33 ms RMS traces of the mix and the three stems,
ebur128 per window, silencedetect at -50 dB. Frames: scratchpad `review-s1v13-d5/`.

**Score: 7.0 / 10** (assuming the sit-talk redraw and a real rise pose land). Without them: 5.5.
**No new blocker.** The two known items (mirrored sit-up room plus braid side; placeholder rise) remain the only blockers.

## Measured timeline around the crash (frame = t x 30)

| Frame | Time | Picture | Sound |
|---|---|---|---|
| 195 to 206 | 6.50 to 6.87 | wet panel, glassy sad eyes, hands clutching blanket | Sad Trio at -27 dB, clock off |
| **207** | **6.900** | startle face swapped in + 8 px jolt (3 frames) | clang onset -7 dB (same frame); music to digital zero (same frame) |
| 208 to 218 | 6.93 to 7.27 | the same startle drawing held, 1.08 to 1.09 creep only | clang rings, -7 to -15 dB |
| 219 to 226 | 7.30 to 7.53 | same drawing, whole panel lifts 44 px (placeholder rise) | rise rustle, clang tail fading |
| **227** | **7.567** | hard cut to sit-talk, already fully sitting, head turned to the door | |
| 227 to 237 | 7.57 to 7.90 | sit-talk held, mouth closed | 7.70 to 7.93 digital zero (0.25 s) |
| 238 | 7.93 | mouth starts to open | "Beta?" onset (strong at 8.03) |
| 238 to 275 | 7.93 to 9.17 | lip flap tracks the voice (closed in the 8.13 and 8.55 gaps) | three voiced bursts: 7.93 to 8.13, 8.20 to 8.45, 8.63 to 9.17 |
| 283 | 9.45 | freeze | silence 9.20 to 9.93 |

Crash to first word: **1.03 s**. Crash to first movement of her body: 0.40 s (and that movement is a camera lift).

## The creator's questions

### 1. Is the reaction NATURAL and INSTANT?

Instant: yes, too instant on the face and too slow on the body. The face swaps on the clang frame itself (0 frames
of latency), then the same drawing is held still for 12 frames (6.93 to 7.30), then the whole picture slides up 44 px
for 8 frames, then she is suddenly fully sitting, then she sits still for another 11 frames before speaking. Two still
pockets (12 f and 11 f) and a camera move standing in for a body move: that is what reads mechanical.

Frame-level fixes:
- **Keep** the clang, the 8 px jolt and the music cut on frame 207. The camera feels the hit first.
- **Move the startle face 2 frames later** (frame 209, 6.967). Two frames of the old sad face under the jolt make it
  read as cause then effect; on frame 207 it reads as one pasted event.
- **Add her sharp inhale (gasp)** 6.97 to 7.15, voiced, about 6 dB under her call. Right now her voice stem is digital
  zero until 7.90: a startled person breathes in on the hit. This is the single biggest naturalness gain.
- **Start the rise at 7.17, not 7.30** (shorten the frozen startle from 0.40 s to 0.25 s, frames 209 to 215).
- **Rise = 0.23 to 0.30 s on the rise-mid pose** (7.17 to 7.40), then **cut on the action** to sit-talk at 7.40
  (frame 222). Total crash to sitting: 0.50 s.
- **Pull "Beta?" 0.30 s earlier** (HER_AT 7.90 to 7.60, everything after it shifts, FREEZE and narrator too, scene
  gets 0.3 s shorter). Mouth opens 1 frame before the audio onset. Crash to first word becomes about 0.73 s; she
  speaks 6 to 7 frames after landing, not 11.
- **Kill the digital zero 7.70 to 7.93.** Let the clang ring decay naturally to about -55 dB under the rise and the
  inhale; a hard hole to digital zero sounds like a dropout on a phone, not a held breath.
- If the rise art is not ready: hold the startle 6.97 to 7.27, cut straight to sit-talk at 7.27 (no fake lift), call
  at 7.52. A direct cut on action reads better than the 44 px slide.

### 2. In-between poses (art requests, at most 3)

1. **rise-mid (the essential one).** Same camera and framing as `p2s1v13-bed-side-hd`. She pushes up on her right
   forearm, head and shoulders 30 degrees off the pillow, the other hand still gripping the blanket edge at her chest,
   blanket sliding off her shoulder, head turned toward the door (screen right), eyes wide, brows up, lips parted
   mid-gasp, braid falling behind her over her LEFT shoulder (toward the door side, to match the sit-talk redraw). No
   phone, lamp off, same moonlight band.
2. **head-lift (startle peak, optional, 4 frames).** Same camera as bed-side. Still lying, but head lifted 2 to 3 cm off
   the pillow and chin turned a little toward the door, eyes wide, both hands still clutching the blanket exactly as in
   the wet panel. Used 6.97 to 7.10 so the startle has a physical flinch, not just a face swap. Build it like
   `make_startle_wet.py` if the body can stay identical.
3. **sit-talk redraw (already scheduled):** draw it as the landing of the rise: torso still leaning toward the door,
   weight on the near hand, mouth open on "Be-". It is the first frame after the cut, so a leaning pose sells the motion
   carrying through the cut.

### 3. Is the lead-up the right length?

It stays sad and every shot moves, but 6.9 s with no line and no event is long for an Instagram hook, and it is very
quiet: **-28.2 LUFS**, 17 LU under the crash window (-11.2). On a phone at normal volume the first seconds can feel
muted. Trim to about 5.2 s: window shot 1.0 to 0.7 s, bed-foot 1.2 to 0.8 s (or drop it; rw to bed-side is a clean
axial cut), bed-side 1.9 to 1.6 s. Lift the music 3 to 4 dB in the lead-up; the crash still lands 12+ LU above it.
(Note: your own hook rule asks for a character line or conflict in the first second; this hook has none until 7.9 s.
The creator chose this design, so not scored down, but it is the biggest retention risk in the scene.)

### 4. The narrator pause

Good. "dekhiye..." decays out by 12.64 to 12.73 and "Ek ghanta pehle" starts at 13.19: a **0.50 to 0.55 s** pause, a
natural breath, not a gap. Only nit: 12.77 to 12.87 drops to digital zero between the two takes' room noise (-77 dB);
inaudible on phones, optional to bridge with a 0.1 s room-noise crossfade.

## Continuity table (every cut)

| Cut | Time | Room | Her position | Blanket | Braid | Hands | Light | Door | Flag |
|---|---|---|---|---|---|---|---|---|---|
| rw to win | 1.50 | win shows lamp + plant on one table under a big double window beside the pillow; rw has the lamp on the headboard table and a narrow window on the right wall | not in win | corner only | n/a | n/a | moon, blue | n/a | **minor, carried from review 1 M4**: window size and lamp position differ |
| win to ft | 2.50 | wardrobe, door, window right: matches rw | lying on her side, facing camera | maroon check to shoulder | behind neck, screen right | one hand at chin | **face lit warm orange** | back wall, shut | **major**: warm face in a room with all lights off |
| ft to bs | 3.70 | matches (axial cut-in) | same | same | same | hand at chin, bangle | **face now cool blue** | upper right, shut | **major**: face colour jumps warm to cool on the cut (M1 fixed in bs/wt/st, not in rw/ft) |
| bs to wt | 5.60 | same camera | same | pulled up over both hands | same | both hands clutch blanket at chin | cool | same | ok, motivated by the rustle |
| wt to st | 6.90 | same | same | same (carried) | same | same clutch (review 1 B2 fixed) | cool | same | ok |
| st to rm | 7.30 | same panel, lifted 44 px | same | same | same | same | cool | same | known placeholder |
| rm to tk | 7.57 | **mirrored room** (window behind her) | sitting up | on lap | **over her right shoulder, in front** | left on mattress, right on blanket | cool, window light from behind | far right | **known, scheduled redraw** |
| tk to freeze | 9.45 | same | same | same | same | same | desaturated grade | same | ok |

Also for the sit-talk redraw: the lying panels show the gold-trim neckline and one bangle; sit-talk has an embroidered
placket and bangles on both wrists. Match the lying panels.

## Other checks

- **Anatomy (full size):** startle and sit-talk faces, hands and fingers clean; five fingers where visible; no seams on
  the startle face paste.
- **Lip flap on her call:** in sync. Opens at 7.93 with the onset, widest on the energy peaks, closes in the 8.13 and
  8.55 gaps, closed by 9.17. Pass.
- **Audio levels:** call -11.5 LUFS vs narrator -13.4 (line 1) and -14.3 (line 2): the call is louder, by 2 to 3 LU.
  Pass, though 4 to 5 LU would sell "calls out loud" better (lower the narrator 2 dB). Music stop: hard, on frame 207,
  -27 dB to digital zero, clearly felt. Silence before her call: currently 0.25 s of digital zero (see fix in Q1).
  Peak -1.9 dBFS overall.
- **Safe zones:** "Part 2" pill around y 250 to 340, x 80 to 310 (below the top UI band); PART 2 title block centred
  around y 1000 to 1300; nothing in the bottom caption zone. Pass.
- **Framing:** she is under half the frame in every shot, background always visible. Pass.
- **Pushes:** `.shk` adds a constant scale(1.012) overscan on top of every shot's move, so `st`/`rm` reach
  1.09 x 1.012 = **1.103** and bed-side/freeze 1.093. Just over the 1.10 cap on st/rm: set st and rm to 1.085, or
  apply the overscan only during the 3 jolt frames.
- **No tears:** glassy eyes only in wet/startle; no streaks or drops. Pass.
- **Background stability:** no part warps; all pose changes are hard swaps. Pass.

## Issues, ranked (with fixes)

1. **Known, blocking:** sit-talk redraw (room orientation, braid on left shoulder, neckline, one bangle). Draw it as a
   leaning landing pose (art request 3).
2. **Known, blocking:** rise-mid art (art request 1); then retime per Q1 (rise 7.17 to 7.40, cut on action 7.40).
3. **Major:** reaction rhythm. Startle face 2 frames after the clang, add her gasp 6.97 to 7.15, call 0.30 s earlier
   (7.60), no digital zero before the call.
4. **Major:** warm face in rw and ft, cool from bs on: add the same face cool layer to rw and ft.
5. **Medium:** lead-up 6.9 s and -28 LUFS: trim to about 5.2 s, lift music 3 to 4 dB.
6. **Minor:** effective scale 1.103 on st/rm (cap 1.10).
7. **Minor:** window shot's lamp table and window size vs room-wide (carried from review 1).
8. **Minor:** narrator 2 dB lower for a clearer call-over-narrator gap; optional 0.1 s room bridge at 12.8.
