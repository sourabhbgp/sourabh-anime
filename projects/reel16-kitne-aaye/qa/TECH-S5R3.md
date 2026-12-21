FIX (small: one B; nothing a viewer would call broken). Film `video/join/hook-to-s5-r3.mp4`, checked 2026-12-21. Times are film seconds (f = frame). Not played in real time; sound measured, not heard.
Proven: 2886 f, 96.20 s, 1080x1920, 30 fps, H.264 + AAC. 0 flash frames. No black, no freeze (blackdetect 0.1 s, freezedetect 1 s: nothing). 11 dropout suspects, all f60 to f236 (locked hook, same as r1). Loudness -15.7 LUFS, true peak -1.8 dBTP (the later lift to -14 leaves 0.4 dB of peak room: limit it, do not just gain).
Cuts: 62.47 (scene 3 to 4) and 79.30 (4 to 5) are clean straight cuts, same style and colour, no click, room -45 dB both sides, no hole. 48.87 dissolve unchanged from r1.
## B, should fix
1. 62.47 to 62.60 (f1874 to 1878), the shortened head of scene 4: the picture cuts to him standing in the hall and the voice comes in 0.13 s later (room -45 dB, voice -22 dB at 62.6, -15 dB at 62.7). He is already mid-look with no breath before it, so it starts a little fast, not a fault. Smallest fix: delay s4 sound by 4 to 6 frames in join-r3.sh (adelay 62466 to about 62620) or keep 4 more head frames. Leave if you like the snap.
2. 83.80 to 83.83 (f2514 to 2515): her front view turns to back view in one frame; the walk after it is now in real steps (f2515 to 2529), so the slide is gone, only the turn is sudden. Fix: one in-between (three-quarter) drawing, on threes.
## C, leave
3. Line crumbs at the old C list times (shifted -0.67 s) are unchanged, not visible at phone size.
## r1 faults, status
- A1 (her right hand arrives broken): GONE. f2804 to 2811 (93.5 to 93.7): arm stays in the sleeve, hand open and closes onto the bat grip over steps, thumb on the correct side, no stub.
- A2 (she slides out): MOSTLY GONE. Walk is now several drawings with feet down (f2515 to 2529); only the turn, see B2.
- B3 (ball arm cut off): GONE. f2490 to 2499 arm lowers whole, no loose line.
- B4 (sofa brightens): GONE. f2144 to 2149 crops show no step (PSNR change only at f2146, 2147: the fixed frames).
- B5 (torn shoulder in the swing): GONE. Changed frames f2612, 2613, 2620 to 2623 only; picture clean.
- B6 (dead 89.6 to 92.9): GONE. Push is now clearly seen (f2640 to 2885: his head grows and rises, hair stays inside the frame), her face and his face inside the safe box.
## Rooms, hands, mouths
Rooms and hands: scene 5 grip, bat, letting go checked at f2640, 2700, 2760, 2830, 2885: five fingers, right sides, no swaps. Hall (s4 head f1874 to 1960): standing, head turn smooth, one mouth style, blink clean.
Sound is the locked wavs from r1 (same join, only offsets moved -0.67 s for scenes 4 and 5): music across 79.3 still level with the room. No dropout, no digital silence.
