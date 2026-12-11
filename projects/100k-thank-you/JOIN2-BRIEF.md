# Join, version 2. Read BUILD2-COMMON.md and PLAN2.md section 3.
1. Script out/join2.py: the ten out/clips2/A*.mp4, 12-frame dissolves (plain sRGB crossfade, linear), each centred on its planned time, handles trimmed. Exactly 942 frames, 31.400 s.
   The dust in A1 to A2 must read as one. Re-runnable in one command, as clips will be replaced.
2. Sound: sound/v2/mix-A.wav for the watching copy. Out: out/100k-v2-music.mp4 (crf 16, aac 192k, faststart) and out/100k-v2-nosong.mp4 (sound/v2/stem-final.wav). Plus out/100k-v2-phone.mp4: 720x1280, under 9 MB.
3. Check every join as 12 consecutive frames, and lip and sound sync at 6.2, 11.1, 12.3, 16.5, 19.3, 22.0, 23.9. Watch for: two of him, a brightness jump, a push that changes speed, dust that jumps, an
   arm that pops (Mummy's waving hand in A5 into A6). Fix what is in the join; report what is in a clip with its time.
4. Contact sheet at 4 frames a second: out/100k-v2-sheet.jpg. Under 10 lines. Time box 15 minutes.
