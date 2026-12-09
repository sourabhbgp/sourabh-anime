# r14o report (R14O-FIX-BRIEF.md): Sourabh's 3 notes on r14n + 3 QA defects

1. Done, all six items, no length change: 4019 frames, 2:13.97. Sound untouched (audio packets equal to r14n's).
2. His crying close (1:49.73-1:50.53): camera only, whole head and hair in frame with headroom, face about 45 % wide.
3. Her lip sync re-charted on the voice stem: "Aur aap ghanti..." (1:52.0-1:56.9); also fixed "Ji... aap kaun?" and the chair "aa gaya!". Her other scene 10 lines checked: fine.
4. Last picture (2:09.0-2:14.0): r14m's small sob back (base to small heave, r14m timing); pull-back, shoes, fade kept.
5. QA: watch out of the hand-off-the-bell insert (bare right wrist, mustard cuff); phone drop clean (no matte edge, one in-between, no cuff patch); child shoes behind her in scene 9 = the door insert's pair.
6. Proof: 3129 frames bit-identical to r14n; 247 codec-only (re-encoded GOP neighbours, worst mean 1.82); 0 frames and 0 packets differ outside the GOP spans.
7. NEEDS HIS YES: nothing. No new body pose: crop, mouths, a wrist edit, a 1-frame in-between, r14m's approved heave, a background prop.
8. Look first: 1:52-1:57 (her finger line at full size), 1:49.7 (his close), 1:28.5 (the drop).

Files: `video/r14o/darwaza-r14o.mp4` (also `~/Desktop/darwaza-r14o.mp4`, cmp identical); picture lock
`video/r14o/darwaza-r14o-pic.mp4`. Splice proof `video/r14o/SPLICE-r14o.md`, `video/r14o/check-e2e.json`. Strip of every
spliced span: `reviews/r14o/r14o-strip.png`. Before-after sheets and full-size crops: `video/r14o/parts/` (`ba-*.jpg`
top r14n, bottom r14o; `crop-<r14n frame>.jpg` left r14n, right r14o). Clips: `video/r14o/parts/o-<a>-<b>.mkv` (FFV1 bgr0).

## Step 0 (baseline)
Every range was re-rendered UNCHANGED from r14n's sources and diffed against decoded r14n (through the clips' yuv path):
scene 10 (`render_o.py` without `--fix` = r14l chain + s10fix + n10fix), 53 frames over the four ranges: mean 1.77,
worst 1.99, 0 % of pixels over 40. Scene 9 (`render_o9.py` without `--fix` = render_n9), 55 frames: mean 1.34, worst
1.70. Codec level; nothing missing. Map checked: r14n = r14m - 212 from r14m 3084 on, r14m - 191 in [2875, 3063),
r14m - 48 in scene 9.

## Per item (all frames r14n)

### 1. His crying close, [3292, 3316) (1:49.73-1:50.53)
- What: the n10 cut-in rendered the S10-10b drawings at z 1.10 > 1.12 (anchor 0.5, 0.32): hair cut at the top, head
  at the sides. Now z 1.00 > 1.02, same anchor, same drawings and face states (press, squeeze, tears), same lamp layer.
  It is the framing his own "pehchaana nahi" shot uses on this plate. Head and hair inside the frame, the lamp at top
  right, face (cheek to cheek) about 42-45 % of the frame width, push still 2 %.
- Before-after: `parts/ba-1-his-close.jpg`, `parts/crop-3300.jpg`, `crop-3311.jpg`.
- Verify: 24 of 24 frames changed (mean 24.9, it is a reframe); clip vs final mean 0.94.

### 2. Her lip sync
Charted on `sound/r14n/stems-r14n-voice.wav` per frame: level, plus the spectrum to place the sounds (nasal and lip
murmur for m and b, sibilant for s, open vowels by their low-frequency drop). Closed on m, b, p; mid on most vowels,
consonants and the s; open on open vowels; mouth still in silence; picture 1 frame ahead; no shape over 4 frames while
she talks (except held vowels, below). Checked frame by frame on mouth strips (360 px and full size) against the level.
- **"Aur aap ghanti aise mat bajaya kijiye... Mujhe laga woh aa gaya." [3364, 3508)** (her raised finger). Why it was
  off: r14m's chart drifted about 4 frames late in the middle: lips closed on the s of "aise" (3399) and on the open a
  of "mat" (3407), mid held for 8 to 12 frames under "ghanti", "bajaya kijiye", and a small round O drawing (it reads as
  an off-model pucker) on "Aur" and "Mujhe". Now: closed on the p of "aap" 3375, the m of "mat" 3403-3405, the b of
  "bajaya" 3409-3411, the M of "Mujhe" 3454; open on "Au", "aa", "ai", "mat", "jaaya", "laga", "aa gaya"; teeth (mid) on
  the s; no O drawing in this shot; closed through the pause 3439-3453 (her gaze drop and family swap stay). Eyes, arm
  drawings and the push unchanged. `parts/ba-2a-finger-mouths.jpg`, `crop-3402.jpg`, `crop-3404.jpg`. 94 frames changed.
- **Other talking shots of hers in scene 10** (mouth strips against the level):
  - "Ji... aap kaun?" [2959, 3034): OFF. The chain's flap opened wide on the hum before "Ji" (2973-2975), held wide open
    on the long close vowel "Jiii" (2984-2991), puckered on the J, and opened on the final n. Fixed the same way on the
    same S10-09b drawings (closed, mid `m09b-mid`, open, round): closed on the hum, mid on J and "Jiii" (a held vowel:
    mid for 10 frames, no flapping on one sound), closed in the pause, open on "aa", closed on p 3019-3023, open on
    "kau", round on "u", mid on n. Mouth region only; her eyes and blinks are the chain's. `parts/ba-2b-aap-kaun.jpg`,
    `crop-2990.jpg`, `crop-3016.jpg`. 60 frames changed.
  - Chair "Mera Beta aa gaya!" [2819, 2843): slightly off. The open mouth stayed through the quiet dip before "aa"
    (2820-2822, -27 to -34 dB). Re-timed on the stem (mid in the dip and on the g and y, open on the vowels, lead 1).
    `parts/ba-2c-chair.jpg`. 11 frames changed.
  - "Mera Beta?" close (3250-3291), "Woh toh itna sa hai" (3316-3359), "Ghar jaiye, Beta. Aapki Maa raah dekh rahi hogi."
    (3664-3781): fine (closed on the B of Beta, open on the loud vowels, still in the silences). Not changed.

### 3. Last picture, [3876, 4010) (2:09.20-2:13.67)
- n10's big heave (`back17-big`, mid > big > mid on fours) is off. r14m's own sob is back exactly: base <> the small
  heave drawing (`heave17`, r14m's region and mask) for 4 frames at r14m's frames 4093, 4101, 4109, 4129, 4151, 4173,
  4195 (r14n 3881, 3889, 3897, 3917, 3939, 3961, 3983). n10's slow pull-back 1.22 > 1.0, the shoes and the fade are
  unchanged (105 frames changed: only the heave frames and n10's heave frames, which are base now).
- `parts/ba-3-last-picture-heave.jpg`, `crop-3880.jpg`, `crop-3882.jpg`.

### 4. Watch in the hand-off-the-bell insert, [3508, 3529) (1:56.93-1:57.63)
- The right hand on the wall wore a silver watch with a white cuff. Codex edited the wrist of each of the 4 insert
  drawings that show it (`ins13-new`, `-s1`, `-s1b`, `-s2`): watch out, bare wrist, mustard shirt cuff under the black
  coat sleeve, as in the bell POV (2684). Each edit was registered on its crop (ECC, cc 0.99) and pasted only inside the
  wrist box where it differs; the s2 drawing's last 10 rows (under the Codex crop) inpainted. Hand, fingers, sleeve,
  button, scarf and wall are the drawings' own pixels. Watch is now only on his left wrist everywhere.
- `parts/ba-4-watch-insert.jpg`, `crop-3508.jpg`, `crop-3517.jpg`, `crop-3525.jpg`. Art: `video/r14o/art/raw/w-*.png`,
  `art/prep/wrist.py`, fixed raws `art/n10raw/ins13-*.png`.

### 5. Phone drop, [2656, 2684) (1:28.53-1:29.47)
- a) The matte edge: n9 found the arm regions in a box starting at plate x 600, so the chest and low drawings lost the
  left of the hand and phone (straight line, frame x about 450). Now found in a box from x 330: whole hand and phone.
- b) The 300 px jump: one in-between at 2656 (the chest drawing's arm turned 16.6 degrees about the elbow below the frame
  and scaled 1.14, half way to the collar drawing, measured on the two drawings). Timing: slip 2650-2653, collar
  2654-2655, in-between 2656, chest 2657, low 2658, gone 2659 (was chest 2656-2657): an accelerating fall 4, 2, 1, 1, 1.
- c) The ribbed cuff patch on the sweater (plate about x 1064-1347, y 2080-2379, in the gone layer and the chest and
  low drawings) inpainted to plain sweater.
- Same registration and the one shared under-layer as n9 (ear, collar, face never change between drawings).
- `parts/ba-5-phone-drop.jpg`, `crop-2655.jpg` to `crop-2658.jpg`, `crop-2670.jpg`. Art: `art/s9feat/`, `art/prep/limbs2.py`.
  28 frames changed (2656 on; 2650-2655 identical).

### 6. Shoes behind her in scene 9, [2358, 2507) and [2537, 2581)
- The black dusty pair by the door (125 px, 0.40 of the door leaf) is replaced by the door insert's child pair cut from
  `door-day3a` (brown-grey, black toe caps), scaled to 85 px = 0.27 of this door's leaf (about 314 px), toned to this
  room (floor-to-floor gain), softened like the background, soft contact shadow, at the same spot. The old pair and its
  floor reflection removed row by row (the door's bottom edge kept). Her face, mouths and eyes untouched.
- `parts/ba-6-her-close-shoes.jpg`, `crop-2400.jpg`. Art: `art/prep/shoes9.py`, `art/s9feat/her-shoes.npz` (+ preview).
  Every frame of both ranges changed (the prop only, mean about 1.1).

## Splice and output
`video/r14o/splice_r14o.py` (r14n's tool: only the closed GOPs round each range re-encoded with the master's x264
settings, every other packet stream-copied, then both files decoded whole and compared) on
`video/r14n/darwaza-r14n-pic.mp4`, all eight in-place clips in one pass: **PASS** (`SPLICE-r14o.md`). Then
`darwaza-r14o.mp4` = the r14o picture lock's video + r14n final's audio, both stream-copied: video packets equal to the
picture lock (framemd5), audio packets equal to `video/r14n/darwaza-r14n.mp4`, so the PCM is r14n's exactly.
End to end (`check-e2e.json`): 4019 frames; 3129 bit-identical; 643 changed, all inside the eight fix ranges; 247
codec-only outside them (worst mean 1.82, all inside the re-encoded GOP spans). Rendered frames vs the final: mean 1.26
(12 spot frames, worst 1.53).

## Rebuild
`build/render_o.py <out> <a> <b> --fix` (scene 10, r14m numbers: chain + s10fix + n10fix + `build/o10fix.py`),
`build/render_o9.py <out> <a> <b> --fix` (scene 9, r14m numbers: render_n9 + the hand layers and the shoe patch),
`build/clips.sh`, `splice_r14o.py`, `build/ba.py`, `build/changed.py`, `build/e2e.py`. Heavy jobs ran in the shared lock
(`locked.sh`). Scratch (`work/`) deleted.
