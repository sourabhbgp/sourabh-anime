# Edits music test, Thoda Waqt S1: report (2026-11-16)

Worker agent report for `EDITS-BRIEF-S1.md`. Nothing was exported, shared, posted or committed. No settings were changed.
The only other Edits project ("Example project") was not touched.

## How Sourabh plays it

The project **"Thoda Waqt S1 music test"** is saved and open in Edits for Mac (on its own Space, behind the terminal).
Switch to the Edits window and press **space** (or the play button). The playhead is at 0. Length 39.7 s.

## What the library has

Full list with exact titles, artists and lengths: `EDITS-MUSIC.md` (same folder).

- **Not found:** Varun Sunil's Snehithane reprise (searched "Snehithane", "Snehithane Varun Sunil", "Snehithane reprise"),
  and Joji's original "Glimpse of Us" (covers only).
- **Found (all licensed):** Snehithane in four other versions (violin instrumental, rendition, whistle cover, Afropop),
  plus the Hindi original "Chupke Se"; Channa Mereya (original, instrumental, unplugged, slowed); Agar Tum Saath Ho
  (original, flute, instrumental); Someone You Loved (Lewis Capaldi, instrumental); Glimpse of Us (piano instrumental,
  slowed); Rain (Motohiro Hata).
- **Royalty-free:** almost nothing sad. "sad", "sad piano", "heartbreak", "melancholy" and "piano" all return 0
  royalty-free tracks; the Royalty-free browse tab is upbeat. One match: "The Nature Of Memories", Dhruv Goel, 2:32.
- Licensed songs are Instagram only: Edits removes them from files exported to the Mac, so they can't be used on YouTube.

## What was built

| Track | Content | Timeline | Source in/out | Volume | Fades |
|---|---|---|---|---|---|
| Video | `S1-01.png` still (made into a 39.7 s 1080x1920 MP4 by ffmpeg) | 0 to 39.7 s | | | |
| Audio 1 | `S1-mix.wav` round 6 (voices, rain, foley, no music) | 0 to 36.67 s | 0 to 36.67 | 1.0 (0 dB) | none |
| Audio 2, "song low" | Snehithane x Chupke Se Violin (Instrumental), Adharsh Arjun (licensed, 1:04) | 2.4 to 22.0 s | 15.2 to 34.8 | 0.22 (about -13 dB) | in 3.5 s, out 5 s |
| Audio 3, "song full" | same song, same sync | 17.0 to 39.7 s | 29.8 to 52.5 | 0.70 (about -3 dB) | in 5 s, out 3 s |

Project: 9:16 (1440x2560 canvas), the Edits default. Files were copied into the Edits sandbox at
`~/Library/Containers/com.burbn.basel.mac/Data/tmp/thoda-s1/`.

**Why the song is on twice:** Edits has no volume keyframes (keyframes are only opacity and transform). So the soft copy
fades out from 17 to 22 s while the full copy fades in over the same span, both playing the same samples. The sum rises
smoothly from soft to full while she leaves (exit starts 17.12, gone 21.32), holds through the knees (24.17) and the cry
(30.52), and fades out from 36.67 (scene end) to 39.7. Diagram of this: `edits-test.png`.

**Why this song:** it is the closest Snehithane to the reprise he wanted, and it is instrumental, so no sung words fight
the dialogue.

**Section used:** 15.2 to 52.5 s of the 64 s track. Edits marks "popular segments" at 1.5, 16.5 and 37 s. I treated 37 s as
the song's build and placed it at the knees (about 24 s on the timeline).

## Levels checked

- `S1-mix.wav` alone: -16.3 LUFS integrated (Edits' loudness tool). Edits reports a sample peak of +0.5 dB, but ffmpeg
  measures the file's true peak at -1.9 dBFS, so the file itself is clean.
- Playback meter, whole project: output peaks about 0.86 (about -1.3 dBFS), no clipping.
- Song alone (mix set to 0 for the check, then put back to 1.0): peaks about -17 dBFS under the dialogue (about 15 dB below
  the voice peaks), about -5.5 dBFS once full (26 to 34 s). From 26 to 34 s the song is louder than the mix.

## Unsure / not done

1. **Whole-project loudness not measured.** Edits' loudness and level tools can't read licensed songs ("no readable source
   file"), and an export would remove the song. My estimate is about -15 to -16 LUFS integrated, from the mix's -16.3 and
   the playback peaks. This is not measured.
2. **The song's section is a guess.** I couldn't look at the licensed song's waveform, so I don't know that its build really
   sits at 37 s. If the opening-up lands early or late, slip both song clips together by the same amount: select one, use
   Slip, then do the same on the other so they stay in sync.
3. **The soft level under the dialogue was not heard.** At -13 dB it should keep every word clear (15 dB margin on peaks),
   but no one has listened yet. If it's too loud, lower "song low" only.
4. **The "full" level could be too strong for the cry** (30.5 s). The song is louder than the mix from 26 to 34 s. If his
   cry gets buried, drop "song full" from 0.70 to about 0.5.
5. **`edits-test.png` is not a real screenshot.** Edits is on another Space, and both screencapture and ScreenCaptureKit
   failed to capture it there. Bringing Edits to the front would have taken focus while Sourabh was typing, so the image
   is a timeline diagram drawn from Edits' own clip data (exact times, volumes and fades).
6. The still is S1-01, as the brief names, not S1-00w (the first cut in `timing.json`).
7. Edits' auto ducking was not used: the mix carries constant rain, so ducking on it would keep the song down the whole
   scene, including after she leaves.
