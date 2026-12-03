#!/bin/zsh
# QA set joined at the reference times (plan S3-PLAN.md, relative to 61.3 s, +0.5 s lead-in). Each take's first word
# sits on its reference line start; line 2's four phrases sit on the reference phrase starts (63.2, 64.6, 68.6, 70.5),
# cut in the middle of its own pauses. No level, tempo or pitch change.
cd "${0:A:h}/.."
ffmpeg -v error -y \
 -i v2/maa1-maa-c.mp3 -i v2/maa2-maa-c.mp3 -i v2/boy3-single-f.mp3 -i v2/boy4-single-e.mp3 -i v2/maa5-maa-a.mp3 -filter_complex "
 [0:a]aresample=44100,adelay=390:all=1[l1];
 [1:a]aresample=44100,atrim=0:1.79,asetpts=PTS-STARTPTS,adelay=1450:all=1[a];
 [1:a]aresample=44100,atrim=1.79:3.355,asetpts=PTS-STARTPTS,adelay=3130:all=1[b];
 [1:a]aresample=44100,atrim=3.355:4.495,asetpts=PTS-STARTPTS,adelay=7125:all=1[c];
 [1:a]aresample=44100,atrim=4.495,asetpts=PTS-STARTPTS,adelay=9095:all=1[d];
 [2:a]aresample=44100,adelay=17370:all=1[l3];
 [3:a]aresample=44100,adelay=23440:all=1[l4];
 [4:a]aresample=44100,adelay=27220:all=1[l5];
 [l1][a][b][c][d][l3][l4][l5]amix=inputs=8:normalize=0:duration=longest,apad=pad_dur=0.6[o]" \
 -map "[o]" -ac 1 -c:a libmp3lame -q:a 2 qa-v2/qa-set.mp3
