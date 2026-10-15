# S7 review 2 (fresh eyes), render `render/s7-v2.mp4` (52.37 s) and the join `out/p2-s1-s7.mp4` (S7 from 110.43 s)

Reviewer: fresh-eyes agent, 2026-10-06. Method: 2 fps contact sheets; cut detection (all 24 cuts land on the builder's
v2 table: 1.20, knock swaps 1.77 / 2.00 / 2.47 / 2.70, 3.47, 4.30, 5.90, 8.90, 11.90, 15.07, 17.37, 21.77, 22.97, 25.20,
30.30, 32.40, 35.67, 37.17, 38.37, 41.77, 43.27, 46.17, 48.97); full-size frames and face crops at every shot, swap and
dissolve; 15 fps mouth strips; a frame-difference scan for wobble; 0.5 s / 0.1 s / 50 ms RMS and peak on the render and
on the voice, foley and music stems; EBU R128; a second-difference click scan on the S7 mix and on the join stems.
Times are S7 scene time, with the join time in brackets (+110.43). Deliberate choices are judged as executed only.

## Score: 8 / 10 as the emotional peak (v1 was 7)

v2 fixed most of review 1: the knock is now a visible action, there is real suspense before the door opens, the ribbon
is loose at the palm, shot 19 no longer resets to the recognition face, the piano is audible again on the inside, and the
palm rise is a real rise (mix about -31 to -21 dB RMS, 48.95 to 51.5). There are two new problems: a click at the S5 to
S7 join and a loud card-open spike. Two things are still open: the palm is still a small wide two-shot, and the last
face before the palm reads as content rather than holding back tears. Fixing those four puts it at 9.

## The 3 strongest moments

1. **37.15 to 46.15 [147.58 to 156.58]: card front, recognition, thumb, inside.** The S5 card face sits naturally in her
   hands. The thumb settles on the drawn boy, and "MUMY / I LUV YOU. / SOURABH 2-B" is big and readable with the ribbon
   and gift paper hanging loose. It is still the best stretch of both parts.
2. **1.20 to 8.90 [111.63 to 119.33]: the knock and the door.** Back, hit, back, hit is clear at full size (knuckles on
   the wood on the hit frames, sound on the hit frame within 17 ms). Each knock lands in true silence, then her side
   (phone face down, the dupatta, eyes closed) and him waiting mid-hall with the clock. The latch at 7.62, then the warm
   gap with her shape in it. This is now real suspense, and nothing is said for 9.85 s without it dragging.
3. **25.20 to 26.0 [135.63 to 136.43]: concern, then the tease.** The concern face (brows up, mouth soft) changes to
   the bright open-mouth "Achha..." with no visible head jump at the hard swap. She lifts the mood exactly as briefed.

Also good: "Happy birthday... Mummy" lands with no bed under it, and `ots-hb` (34.1 onward) is the saddest, truest face in
the scene. The palm faces are lovely at full size (her warm smile; his ashamed, eyes-down face). The background is
stable: the only frame-difference bands are the h2 push and the two card pushes, which are smooth moves and not jumps.

## Issues, ranked by severity

### 1. HIGH (picture): the palm, 48.95 to 52.35 [159.38 to 162.78], is still too small to land the payoff
The push now reaches 1.10, but her face is still about 100 px wide on the 1080 frame. In pose 1 his mouth is under her
palm, and the pose-2 change (his shy smile) can't be seen at phone size. Review 1 asked for a closer two-shot, and only
the push cap was applied. This is the last image of the peak, and it reads as two small figures in a corridor.
**Fix (picture only):** draw a closer two-shot (waist up, each about 50 percent of the frame height, her lamp-lit room
still visible behind), keeping the two poses and the 0.4 s dissolve. If no new art: start the push already at 1.06 and
end at 1.10 with the origin on her face and hand rather than between them, so her smile is the subject.

### 2. MEDIUM-HIGH (picture): the beat before the palm reads "content", not "holding back tears", 41.77 to 48.95
The face arc after the card goes `recog` (38.37 to 40.65): bright eyes, lips parted in an open smile, more a pleasant
"oh!" than a catch in the throat. Then `read` (40.65 to 41.77 and 46.17 to 48.95): eyes shut, brows a little up, a soft
smile. The storyboard's shot 19 ("the long blink, chin tight, lips pressed: she fights it and wins") is not on screen:
46.17 to 48.95 is the same serene face as 41.0. The scene's sadness peaks at `ots-hb` (34.1) and then relaxes just where
the cry should build. **Fix (picture only, one face edit from the original `ots`):** for shot 19, lids low but not
closed, lips pressed with NO smile, inner brows up, chin tight (no tears). Hard-swap to it about 1 s into shot 19 so the
palm's smile is the release. Optionally soften `recog`'s open smile to a smaller parted-lips look.

### 3. MEDIUM-HIGH (audio): "Happy birthday... Mummy" is the loudest thing in the scene, 32.54 to 33.72 [142.97 to 144.15]
In the mix, 0.1 s RMS is -12 to -17 dB, with peaks pressed into the -1.9 dB ceiling. That is 3 to 5 dB above her "koi
baat nahi" and above his own earlier lines, which got -3 dB in v2. Nothing is under it, so the hesitant, ashamed line
jumps out at the listener. **Fix (audio, gain only, no re-cut):** -4 dB on beat 06 in `mix.sh`, using the same
`volume=...:enable='between(t,a,b)'` method as beats 02 and 03. Check it still sits clearly over the clock.

### 4. MEDIUM (audio, join): a click at the S5 to S7 join, 0.00 [110.433]
Review 1 found this join clean, but it isn't in v2. S5's `music-join.wav` ends with 17 zero samples where the waveform
was at about -0.07, and S7's continuation opens at -0.004. The joined mix steps from -0.058 to +0.008 at 110.435 (second
difference 0.076 against a local 99th percentile of 0.003), under a bed at -22 dB RMS. It is a soft tick on headphones,
right on the hard cut. **Fix (audio, join script):** a 5 ms crossfade at the join, or build S5's bed without the
trailing zeros, or start S7's bed from S5's last real sample.

### 5. MEDIUM (audio): the card-open spike, 44.02 [154.45]
`paper-open.mp3` at gain 0.15 peaks at -6 to -9 dBFS against -30 to -35 dB RMS around it, while the piano is only just
coming back. It is the loudest non-voice sound in the scene, in a sleeping house, on the most delicate insert.
**Fix (audio):** gain 0.15 to about 0.05, and low-pass it at about 4 kHz.

### 6. LOW-MEDIUM (audio): the recognition silence runs 2.7 s, not 1.5 s, and starts on the card, 37.45 to 40.15
The plan's window is 38.35 to 39.85 (v1 34.0 to 35.5, shifted), so only the 39.15 tick should go. `foley.txt` also drops
the 38.15 tick, so the digital silence starts 0.9 s before the cut to her face. **Fix (audio, one line):** restore the
38.15 tick. The silence then begins on her recognition face, as planned.

### 7. LOW-MEDIUM (picture): the concern face is on for only 0.67 s, 25.20 to 25.87
After the cut it is gone before most viewers register it, and it is the one moment she sees he is unhappy.
**Fix (picture only):** cut from `mum` to `door-concern` right after "Sab theek hai" ends (about 24.6), so concern holds
about 1.3 s. The voice is untouched, and the silent hold moves from her `mum` face to the concern face.

### 8. LOW (audio): the knocks are very dry, 1.75 and 2.45 [112.18, 112.88]
Each is P1's 70 ms tap (peak about -14.5 dBFS) in pure digital silence. Picture and timing sell the knock, but the sound
is closer to a click than a knuckle on a wooden door in a hallway. **Fix (audio):** layer a soft low body under each hit
(a 150 to 200 Hz thump with about 150 ms of decay, about -10 dB under the tap), or add a short small-room tail. Keep the
two single raps 0.7 s apart: the hesitation reads.

### 9. LOW (picture): the door opening is small in frame, 7.70 to 8.90 [118.13 to 119.33]
The door is about 80 px wide in the stepback wide shot, and the opening is a 0.4 s dissolve to a gap of about 25 px with
her silhouette. It reads at full size and passes on a phone, but the suspense would land harder bigger.
**Fix (picture only):** during the 1.8 s wait, drift the push origin from between him and the door onto the door (for
example SB_C toward the door, ending at 1.08), so the gap opens in a larger part of the frame. Small extra: the
silhouette in the gap looks like a bun, while she wears a braid.

### 10. LOW (picture): the h2 push is fast for sad mode, 21.77 to 22.97
1.04 to 1.10 in 1.2 s is about twice the rate of every other push (a steady frame-difference band from 22.1 to 22.6). It
reads as a small zoom-in on him. **Fix:** 1.06 to 1.10, or start the shot already at 1.08 and push only to 1.10.

### 11. LOW (picture): his face is still small in `him`, 15.05 to 17.35, 21.77 to 22.97, 30.30 to 32.40
His face is about 120 px wide even at 1.10. `him-up` (31.25) reads more as wary than ashamed at this size. Leave it
unless the palm is redrawn in the same art session.

## Checked and fine
- **Knock picture:** back and hit are distinct poses, with knuckles on the wood on the hit frames. The hard swaps read as
  a cartoon knock, not a glitch.
- **Door geography:** the chest with the covered plate sits right of her door in `stepback`, `door`, `ots` and `palm`.
- **Lip flap:** "Khaana kha liya, beta?" and the "Achha..." tease were checked at 15 fps. The mouths move inside the words
  and stay closed in the gaps. "woh..." on `him` moves on the word. The tease mouths keep her face.
- **Safe zones:** the card header top is at about y 250 to 270, inside the 220 line with about 30 px to spare (the
  card's top corner border crosses it, which is fine). The inside text is at y 480 to 800 and x 160 to 640. The palm
  faces are at y 700 to 800. Nothing important is under the right UI band.
- **Loudness:** S7 render -17.0 LUFS integrated, true peak -1.8 dBFS; the S1 to S7 join is -14.1 LUFS, true peak -1.8.
  Inside S7, the only clicks are the intended latch (7.63) and the card open (issue 5).
- **Music:** out from about 0.5 s (S5's bed dips in about 0.5 s on the time-jump cut; acceptable as a hard sound cut);
  back very low under her first line; out under his breath and absent through "Happy birthday" and the card; piano back
  at 43.3 at about -36 dB RMS, reading at -29 to -33, palm rise to -21.
- **Continuity:** the ribbon is loose at the palm; his headphones are on his neck and his slides are on; her dupatta is
  the same in every panel; no tears anywhere; no text but the card; no Devanagari; no em-dashes.

## Does the peak land?
Up to the inside page, yes, and better than v1: the knock and the door now build real suspense, and the card section is
paced well. The cry has to come in the last 7 s, and it is held back there by a serene face where she should be
fighting tears (issue 2) and a wide palm where the faces can't be read (issue 1). Both are picture-only. The audio fixes
(issues 3 to 6) are small gain or join edits.
