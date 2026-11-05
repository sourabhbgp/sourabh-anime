# Draft E2 notes (make_hf_e2.py, video-e2/), on top of E1-NOTES.md

`render/e2-pic.mp4` 1890 frames. `render/s1-s5-E2.mp4` 3387 frames, 112.90 s, audio mix-film-E1-final.wav unchanged. Framing kept: 1.05 and 1.15 pushes. `make_e1_states.py` was extended (hand6 mask, cord, e2 patches), so rerunning make_hf_e1 would no longer reproduce E1's hand6.

## QA
- M1: shot 1 now runs to t 2.90: the wide closes on her until bindi and earring sit where M-medium has them, then the 14 frame dissolve. Heads coincide. The tray and far arm still differ between drawings and ghost softly.
- M2: cord baked in `up-e1/C-call-cord.png`: M-medium's coil laid along her far arm at 1.4x, plain part drawn over the rail. It passes behind her shoulder between the two.
- M3: hand6's patch and falloff masked off table, tiles and blanket edge.
- m2, m3: eye state fades cut to 2 to 4 frames, smile mouth 10. m4: moot, the sobs are on the P-dry face. m7: fixed. m8: see below.
- Left: m1 (needs in-between drawings), m5 (needs a second tablet drawing), m6, m9, m10, m11, m12, m13 (his calls or leave).

## Taste
- t 32: no black. S13 closes slowly (crop 700 wide by t 32.3) and crosses on shut eyes in 5 frames at a dim low point (dip 82 %). The heads are 1.65x apart in size and about 80 px apart, so they do not register; closing that fully needs a fast zoom. Some blend shows at about a fifth of brightness on 959 to 961.
- Smile: full from about t 44.45, fade starts 45.70, about 1.25 s (E1 0.48). Fade 45.70 to 47.20, 1.5 s, low point 84 % at 46.55, 8 frame swap there. Shot 15 clear from about 47.2 to 48.5, 1.3 s (was 2.5).
- Bowl to glass: 0.5 s on her face between them (5.43 to 5.93). The bowl is 1.03 s, the glass 1.47 s, shot 3 timing otherwise kept.
- S13-lips: dissolve in 28.90 to 29.60, full plate; at 29.70 it fades over 6 frames while a cut-out hand steps down on twos. Swallow sound unmoved.
- P-dry: warped on P-word landmarks, on from 32.00, fades 33.00 to 33.27, eyes opening. Tear: P-hard's heavy tear, cut out, runs down in 6 steps 33.30 to 33.93, a cover of dry skin holds until then. It stays to the end of the shot (the thin one never returns).
- P-hard: upper face only, warped on P-word; fades in from 38.00 to 38.40, out 41.20 to 41.60. Mouths stay the sheet's (one mouth style, needed for lip flap), so P-hard's own wide mouth and nose scrunch are not used.
- Scene 5: only N5-01, 02, 03 plates graded. Glow on walls and ceiling falls to the hall's cold colour, floor spill to the hall's floor colour, door opening and frame a gain of about half. He is not touched. N5-05 onward unchanged.

## Sound at film 94.75 to 95.5
Voices stem -37.1 then -28.5 dB at 94.50 to 95.00, gone by 95.00: hit b8, Mummy's smile breath (`mummy-s4-smile-breath-6.wav`, placed at 94.55). From 95.00 the music return takes over (-37.7, -33.8). Room and foley have nothing there. Mix unchanged.

## Weak spots
Slight second head in the dim at t 32. Hand lowering ghosts for 6 frames. Faint warm trace left at N5-03's threshold. Not independently QA'd.

# Draft E3 (make_hf_e3.py, video-e3/)
`render/e3-pic.mp4`, `render/s1-s5-E3.mp4`: 3387 frames, 112.90 s, same audio. E1 and E2 renders untouched.
- N1, N2: regional hall grade removed. D4's plates with one grade on every Scene 5 plate, no masks: gain B .97, G .87, R .79, then a shoulder above 130 at .65 (`s5_grade`). The door is calmer and the same in every shot, but brighter than shot 15's night-bulb level; going further would hurt him and the hand shots. The grade also cools all of Scene 5 a little, including his skin and the hand in N5-06, N5-07.
- N3: hand-lowering cut-outs removed. S13-lips dissolves in 28.90 to 29.30, clean to frame 896 (film frame 2393), 3 frame join; two arms on 2390 to 2393. Two arm poses overlap on 2394, 2395 only. The arm is not seen lowering.
- Shot 15: fade 45.70 to 46.70, low point 46.25, end dip shortened to 48.65 to 49.10 (was 48.50). W15-end clear about 1.9 s. Smile hold unchanged.
- n2: cord narrower, stripes softer, wedge gone, start feathered; a small gap remains at the sleeve. n3: join 4 frames. n4: P-hard fades 6 frames.
- Not independently QA'd.

# Draft E4 (make_hf_e4.py, video-e4/)
`render/e4-pic.mp4`, `render/s1-s5-E4.mp4`: 3387 frames, 112.90 s, same audio. Only shot 14 differs from E3, plus S13's last crop to meet it. No P-* frame is used.
- Shot 14 = D4's N4-PEAK-dry, its mouths, blinks, squeeze, smile and tear reveal, drawing unchanged. Tear 32.85 to 33.95. Eyes open from shut at 32.80. Blink-wet 35.45, 37.38, 42.60, squeeze on the last bai (36.58). Smile 44.10 over 20 frames. Mouth spans are E1's, QA-passed on this take, closed in every pause.
- Push 1.10 to 1.50, one constant move to 46.40 (D4 went to 1.82), head about a third at the end. It starts left of D4's anchor to sit nearer S13's head and ends on it.
- One whole-frame gain on plate and patches: B .97, G 1.02, R 1.07. Skin already matched; a bigger gain would clip it, so the room stays cooler.
- Lint: second warning is duplicate_media_discovery_risk, the three k-blink-wet layers sharing one file. Rendered correctly.
- Set jump: from warm pink room, curtain and open door to purple room, bars, striped wall and a lamp further off; also a different hair and pillow. Softened by the dim join, not hidden. Same again into W15-end, where the fade carries it better.
- Not independently QA'd.

# Draft E5 (make_hf_e5.py, video-e5/)
`render/s1-s5-E5.mp4`, audio mix-film-E5-final.wav. Shot 14 keeps the old N4-PEAK-dry room (his call: viewers watch the face; N4-PEAK-room not used). Push 1.0 to 1.2, lamp in frame. Clean smile lips, varied mouths half/ta. Not QAd: one QA at the end of the film only.
