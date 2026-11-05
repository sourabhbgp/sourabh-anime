# Reel nine: fix draft 4 into draft 5, QA it, then STOP

Repo root /Users/sourabh/Desktop/sourabh-anime-reel09, project projects/everyday-ai-anjaan-aadmi-hi/. Edit video/build_v3.py. Read BUILD-V3-REPORT.md. Audio stays out/audio-v8.wav. Output out/draft-5.mp4. Sourabh said: fix whatever is needed and complete it.

Fixes:
1. Shot 8 (Mummy "Arre!", plate H-v2): at about 0:10 her patched closed mouth sits on a face drawn with a dropped jaw, so it looks wrong. Never show a closed mouth on this shot. Use the plate's own open mouth, or only the open and wide mouths, for the whole shot. Check the plate at the frame just after the cut too. If her mouth is open before "Arre" starts, move the cut into shot 8 so it lands 1 or 2 frames before the word.
2. Shot 5 (close step): the 6x crop is a soft black leg. Replace with C-v6.png at about 1.8x, centred on his two flip-flops and the floor light, sharp, no leg blob filling the frame. Locked. If a sharp crop is impossible, keep shot 4 on screen until the yawn and drop shot 5.
3. Cut from shot 6 to shot 7: move to 8.73 s so "Mummy" starts on the hero's sleepy frame.
4. Shot 12 blink: try one closed-eye patch for F-v1 with Codex (prompt on stdin: codex exec --skip-git-repo-check -s workspace-write --ephemeral --image <face crop> - < prompt.txt), same face, only eyelids closed, glasses unchanged. Use it for 5 frames at about 16.9 s. If it does not fit cleanly, skip it.
5. For any other frame where the closed mouth looks wrong against a plate drawn with an open mouth, apply the same rule: use what the plate supports.

QA, after the render: extract frames with ffmpeg. Build contact sheets at 2 fps, and for each talking shot a strip at 5 fps cropped on the actual speaker's face, using each plate's box.json through the camera. Check every crop really contains the mouth before sending. Send them with scripts/claude_review.py (use .venv-parler/bin/python) to an independent reviewer who knows: hard cuts and a locked camera in the bright half are deliberate, no stickers is deliberate, Mummy and Papa are not in every shot by design. Ask only for broken frames, bad mouths, wrong faces, bad crops, hands. Fix real problems once, and re-render. Do not change the story, shots or art beyond the fixes above.

Run the checks: 25.45 s, 0 black, flicker_scan, dropout_scan, -14 LUFS. Report short: what changed, the QA result, what is still weak. Save QA text to review/qa-d5.md. No commit, push or post.

## Audio changed before this run: use it
Sourabh sped Mummy's two lines by 1.15x. Audio is now out/audio-v9.wav (25.98 s), beats media/voice/v9/beats/, mix media/mix/mix_v9.py. Output draft-5 must be 25.98 s. Every picture time moves:
- up to 3.20 s: unchanged. 3.20 to 6.56: Mummy's first line, time = 3.20 + (t - 3.20) / 1.15.
- 6.56 to 10.99: t - 0.438.
- 10.99 to 16.23: Mummy's second line, time = 10.552 + (t - 10.99) / 1.15.
- after 16.23: t - 1.121.
Apply this to all shot times and paper swaps in build_v3.py, and re-snap the cuts inside Mummy's second line to the new beat 04-maaf (starts at 10.55 on the film). The shot 6 to 7 cut becomes 1 or 2 frames before "Mummy" starts in the beat 03-main-hoon (starts at 7.62). The earlier fix list still applies. A previous run was stopped midway, so check what build_v3.py already has. Also check the new audio with Whisper once: mlx_whisper in .venv-voice, model mlx-community/whisper-large-v3-mlx, language hi.

## Second audio change: this overrides the audio named above
Sourabh removed the pauses in "Arre! Maaf kijiyega bhaisaab!". Audio is now out/audio-v10.wav (25.45 s), beats media/voice/v10/beats/, mix media/mix/mix_v10.py. Output draft-5 must be 25.45 s. On top of the mapping above, every time after 14.9 s on the v9 timeline moves 0.534 s earlier. Line starts now: 01 at 3.20, 02 at 6.44, 03 at 7.62, 04 at 10.55, 05 at 15.74, 06 at 17.91, 08 at 21.80. Paper: dip 14.70, up 19.57, snap 20.50, lower 21.07, last snap 24.80. Re-snap the cuts inside Mummy's line to the new 04-maaf beat in the v10 folder. Whisper check of the audio is already done: skip it.
