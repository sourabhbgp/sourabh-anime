#!/bin/zsh
# Scene 6 v2 QA set joined at the reference times, raw levels, no tempo or pitch change (method of qa/join.sh).
# Origin 126.5, to 138.8. Each take's first active sound (qa/s6v2/measures.jsonl "start") on its reference start:
# s6l1-v2a (start 0.07) on 128.42, s6l2-v2a (start 0.45) on 131.44, s6l3-v2a (start 0.42) on 134.18.
# Speech ends 130.17, 132.86 and 137.93 (cut 138.57, 0.64 s spare).
cd "${0:A:h}/../.."
ffmpeg -v error -y -i s6v2/takes/s6l1-v2a.mp3 -i s6v2/takes/s6l2-v2a.mp3 -i s6v2/takes/s6l3-v2a.mp3 -filter_complex "
 [0:a]aresample=44100,adelay=1850:all=1[a];[1:a]aresample=44100,adelay=4490:all=1[b];[2:a]aresample=44100,adelay=7260:all=1[c];
 [a][b][c]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=12.3[o]" -map "[o]" -ac 1 -c:a libmp3lame -q:a 2 qa/s6v2-set.mp3
