# Ep 02 final v2: checks on the rebuilt irritation opening (builder self-check + Codex blind), 2026-11-28

Outputs: `out/final-v2-nomusic.mp4`, `out/final-v2-music.mp4` (1080x1920, 30 fps, 16.83 s), sheet `out/final-v2-sheet.jpg`.
These are the builder's own checks. The separate continuity checker (gate) has not run on v2.

## Phone size (my look: `look/v2-open-sheet.jpg` at 270 px per frame, strip at 135 px)
| Question (brief) | Result |
|---|---|
| Does the irritation build: few hairs > more > on the eye and lip? | Yes. Hair pixels on his face: 112 at frame 0 (two lone strands), 1,942 after snip 1 (forehead bit, outer cheek), 4,596 after snip 2 (cheek clump, chin, more forehead), 6,126 after snip 3 (bunch beside the nose under his eye, two strands between the eyes, rest of the forehead). Snip 4: one long hair lands across his upper lip |
| Light and cute, not big? | Yes. Neutral > two small blinks > lips pressed > slight squint > tiny "o" puff > eyes slide. No puffed cheeks, no cross-eyes, no big frown |
| Set wobble / plate fixed outside the mattes | Max difference outside the mattes over all 176 frames: 0.012 of 255 (`open/checks.json`) |
| Hair never jumps between steps | By construction: every cluster cell only fades in (3 frames) as its falling lock arrives, and never moves or fades out. Nothing seen on the strip |
| Final face hair = the betrayal shots | Same map as the master (`look/v2-hair-match.jpg`: opening end, test master, S1-08r1): big clump on the picture-left cheek, bunch beside the nose, forehead cluster under the fringe, chin cluster, strays; nothing on the upper lip (the lip hair is blown off by the puff and lands on the cape) |
| Face changes | Only inside blinks (eyes, brows) or by dissolve (lips, 8 frames; puff 4 in, 6 out). No mixed or ghosted eye frames |
| Scissors | Half and open drawings checked at full size: one pair, two blades, no seam, the other hand and kada untouched |
| Cuts | Opening end > S1-02 > betrayal checked at full size (`look/v2-cuts.jpg`); everything after the opening is v1's frames |
| Loudness | no-music -21.4 LUFS, peak -1.6 dBFS (as v1); music mix -15.0 LUFS, peak -2.3 dBFS |

## Blind check, opening only (Codex, read-only, no context; `look/v2-open-sheet.jpg`, 16 frames)
Prompt: "Describe what happens, and how the boy feels at the start, in the middle and at the end, as a viewer would.
Does anything on his face change over the frames, and how? Is his reaction big or small?"
> A boy sits in a barber's chair while the barber holds his hair and snips it with scissors.
> At the start, he looks calm and wide-eyed, watching quietly.
> In the middle, cut hairs begin landing on his face; he blinks and looks increasingly bothered.
> By the end, his eyelids droop and he glances sideways with a slight frown, seeming mildly fed up.
> His face changes as more loose hair collects on his forehead, cheeks and around his chin, while his eyes narrow and his mouth turns down.
> His reaction is small and restrained, mostly blinks, eye movements and subtle changes in expression.

Reads as intended: the build, the cause (cut hair landing) and a small reaction. It did not name the lip hair or the
puff (one frame of 16 on the sheet; it is a 0.5 s beat in motion).

## Blind check, whole reel (`out/final-v2-sheet.jpg`, 17 frames)
> The boy sits calmly as the barber snips his hair, then grows irritated as loose hairs fall onto his face.
> He watches the stern barber pick up a brush and dust his own arm, looking startled and increasingly nervous.
> The barber puts the brush down and resumes cutting; the boy looks up anxiously, then slumps into a sad, resigned expression.

The opening reads. It did not name his smile at the pickup (v1's part, unchanged; v1's own check did name it, so this
may be the frames picked for the sheet).

## Not proven / weak
- The nose twitch (two tiny wrinkle lines) does not read at phone size; the blink carries that beat.
- The falling hair is code-drawn locks (2 to 4 near-parallel hairs); they read as hair at phone size, and at full
  size they are a little bolder than the drawn clippings they turn into.
- Watched as frames and sheets, with sound checked by cue times and loudness, not by ear.

# v4 checks (MORE-HAIR-BRIEF), 2026-11-28 (builder self-check + Codex blind; the continuity gate has not run on v4)

| Question | Result |
|---|---|
| Master face, blind (Codex, `v4/look/master-360.png` at 360 px): "How much cut hair... a little, some, or a lot? Cut hair?" | "A lot of cut hair is on his face. It looks like haircut clippings, though some clumps resemble facial hair." (`v4/look/blind-master.txt`) |
| Sheet, blind (`out/final-v4-sheet.jpg`, same question + what happens) | "A lot. It reads as cut hair, though the dense cheek patches sometimes look like dirt or whiskers." Story: "the boy hopes the barber's brush will clean his face, but the barber brushes his own arm and keeps cutting"; "uncomfortable to hopeful, then shocked and disappointed." (`v4/look/blind-sheet.txt`) |
| Expressions unchanged | Hair-only paste: outside the edit's darker strokes every pixel is the v3 face. Checked old/new side by side at full size for all 11 faces: eyes, mouths, blush, tears, fringe the same |
| Upper lip | Clean in the master and all 11 faces; opening hair mask blocks the lip box. The opening's lip strand is still blown off by the puff |
| Plate fixed | Opening max diff outside mattes 0.021/255; betrayal 0.55/765 (as v2) |
| Seams | None at full size (08r2 checked at 1:1, others at about 1.5x) |

**Weak / open:** the blind checks name "facial hair / whiskers / dirt" for some dense cheek patches (the clumps are
dark and packed); a lighter clump edge would read more like loose clippings. In the wide shots (03W, pickup,
set-down) the face is small, so the hair reads as dark patches. The opening has no strands in the lashes (see NOTES).
