# Scene 3 audio (worker brief): reel 13 "Poora", copy of the reference 0:54.4 to 1:36.0

You are a worker agent. Never call the advisor; if stuck, write what blocked you in your report and stop.
Load and follow the skills: `reel-sound`, `sound-ambience`, `sound-mix`. Sad, quiet scene: real small sounds, no
comic sounds. ElevenLabs is for voices only. SFX only from the sources the reel-sound skill allows; log every file in
`projects/reel13-story-copy/media/sfx/CREDITS.md`. No em-dashes. Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`.

## Copy Scene 2's build
`sound/s2/build_s2.py`, `media/s2/REPORT.md`, `media/s2/S2-cues.json` are the model (Scene 1 and 2 are approved).
Write `projects/reel13-story-copy/sound/s3/build_s3.py` the same way. Scene 3 is a NEW place (home kitchen, night,
one bulb, rain outside), so the classroom beds end; the music placeholder ("At Rest", Kevin MacLeod CC BY) runs on
from Scene 2 sample for sample through the white flash (one continuous reel-wide music, no restart, no jump), and the
reference says the music is a little louder in the kitchen than at school.

## The scene (scene time 0 = reference 54.4 s; length 41.6 s)
Read `projects/reel13-story-copy/S3-PLAN.md` (cuts and lines) and `scene3.html` (frames). Reference audio for timing
and feel: `ref/dl/ref.mp4` 54.4 to 96.0 and its stems `ref/stems/htdemucs/audio44/vocals.wav`, `no_vocals.wav`.
Copy the reference's line starts and gaps (line times in S3-PLAN.md). Kitchen: the gas flame roaring high at the
start (the cause), a pan sizzle, the door opening as he appears (S3-01b), rain outside heard through the window and
wall, a small knot or cloth sound when the tiffin is handed over, near-silence where the reference holds faces,
the door and rain at the end (S3-07). Voice placed where each speaker is on screen (pan and distance, mono-safe).

## Voices (approved by Sourabh 2026-12-02; do not re-record)
The QA set in `projects/reel13-story-copy/voice/s3/QA-v2.md`: `voice/s3/v2/maa1-maa-c`, `maa2-maa-c`,
`boy3-single-f`, `boy4-single-e`, `maa5-maa-a` (check the exact file names there). Sourabh: voice and tone are fine.

## The joins (Sourabh: "make sure the joining and everything looks okay")
- Scene 2 to Scene 3: across the 0.3 s white flash (Scene 2's last 0.3 s), the classroom rain/murmur fades out and
  the kitchen comes in without a click, jump or gap; the music carries across. Build `media/s2s3-join.wav` covering
  Scene 2's last 6 s and Scene 3's first 6 s and measure it (no level jump in the music, speech within 1 LU across
  scenes, no click).
- Loudness per sound-mix, speech at the same level as Scenes 1 and 2 (voice stem -11.2 LUFS).

## Output
`media/s3/S3-mix.wav` (48 kHz) + mp3, 41.6 s; `media/s3/S3-cues.json`; stems in `media/s3/stems/`;
`media/s3/REPORT.md` (sources, licences, placeholders, the join measurements). A stills-plus-sound preview
`media/s3/preview/S3-preview.mp4` built like `projects/reel13-story-copy/art/s2/make_preview.sh` (each frame its own
exact-length clip, then concat; never the image-list concat, it went white once). Use the frames in `board/frames/S3-*`
as they are when you build the preview (a drawing agent is adding tears to S3-04a, 04b, 05a now: if they change
before you finish, rebuild the preview). Then `media/preview/S1S2S3-preview.mp4`: the current
`media/preview/S1S2-preview.mp4` followed by the Scene 3 preview, audio continuous. Check both joins frame by frame
(a frame every 0.25 s around each join) and by ear-free measurement. Reply with one line: the two preview paths.
