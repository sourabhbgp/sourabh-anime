# Scene 3 FRIENDS: their mouths move (patch for the S3 builder)

Worker "friends" of `ANIM-BRIEF-S3-FRIENDS.md`, 2026-11-17. Sourabh (v4/v5): the friends laugh and talk in the audio
but their mouths do not move. Only the friends' MOUTHS change; every other pixel is the approved plate. No video model.
The lead's face is untouched (his blink and smile swap at 31.64 stay, from `faces/s3_faces.py`).

## Merge (done in `build_slideshow_v5.py`, after the faces patch)

```python
sys.path.insert(0, str(HERE / "friends")); import friends
friends.install(globals())     # wraps render_shot, plate and walk_plate (S3-06 with his walk); paints the PLATE
```
`--no-friends` renders without it. Times in 24 fps frames (`f24`), so 30 fps uses the covering frame.

## What moves (S3 clock)

| Shot | Who | States | Timing (from the dry voice as placed by `audio/S3/mix_s3.py`) |
|---|---|---|---|
| S3-06 (19.25 to 22.77) | B (green, stool) | closed / his drawn open mouth | his murmur from 19.9, flap on twos |
| S3-06 | A (red) | his drawn closed smile / a small opening | answers once: his giggle 21.7 to 22.7 |
| S3-08a/b (28.75 to 34.45) | B (light blue, right) | closed, slight, aa, his drawn mouth | his story 29.45 to 31.0; closed after |
| S3-08a/b | A (olive, middle) | grin, small, mid, his drawn laugh | grin before; chuckle 31.21; the burst 31.47 on his drawn (widest) laugh, pulses about 5 to 6 a second; the breath 32.4 to 32.7; a smaller second laugh (mid at most); settles to the grin 33.21 |
| S3-12 (41.25 to 45.6) | B (green) | closed / his drawn mouth | his murmur from 42.0 |

The friends' voices: `envelopes.py` cuts the murmur take (`audio/S3/takes/murmur-1.mp3`) exactly as the mix places it
and splits it by speaker turns (B tells, A laughs). Charts: `make_states.py` -> `states.json` (on twos, one frame ahead
of the sound, closed in silence, fully open at most 4 frames running).

## How the mouths were made (and why not Codex)

`make_mouths.py`, from each friend's OWN drawn mouth (the method of the lead's S3-01b v5 lips and A's S3-07 mouths):
per column, the upper ink line and teeth stay, the dark inside is squeezed, the lower lip line moves up intact (curve
smoothed across columns), skin below; the drawn mouth's soft edge pixels are cleaned (no ghost outline). Closed = skin
plus one ink line along the drawn upper lip. B's profile line and rim light, A's lip shadow tick: untouched. A06's
opening is painted under his own smile line in his line colour. Codex was not used: on S3-01b its mouth cells gave
"two lips" and were replaced by this method; on S3-06 and S3-12 the mouths are about 10 plate px (a Codex edit of a
crop that small cannot keep the line). Same line weight and colour by construction.

## Files
| File | What |
|---|---|
| `friends.py` | the patch: `install(globals())`, `paint()`, `state_at()` |
| `boxes.json`, `mouths/<face>-<state>.png` | box per face (plate px) and the RGBA states (none = the plate's own drawing) |
| `states.json`, `make_states.py`, `envelopes.py` | the charts and how they are made |
| `make_mouths.py`, `work/mouths-<face>.png` | the mouth maker and every state at 7x to 14x |
| `check.py`, `work/strip-<fps>-<shot>-NN.jpg`, `work/outside-<fps>.json` | the check on the real builder |
