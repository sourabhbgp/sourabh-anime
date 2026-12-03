#!/bin/zsh
# QA sets joined at the reference times, raw levels, no tempo or pitch change. Each take's first active sound
# (measures.jsonl "start") sits on its line's reference start.
# Scene 4 (origin 96.0, to 117.6): BULLY s4bully-e on 96.82; BOY s4boy-e on 113.70 (0.34 s before the reference 114.04,
#   so its 3.69 s of speech ends 117.39, before the cut at 117.43).
# Scene 6 (origin 126.5, to 138.8): s6l1-a on 128.42, s6l2-a on 131.44, s6l3-c on 134.18 (ends 138.30, cut 138.57).
cd "${0:A:h}/.."
ffmpeg -v error -y -i takes/s4bully-e.mp3 -i takes/s4boy-e.mp3 -filter_complex "
 [0:a]aresample=44100,adelay=760:all=1[a];[1:a]aresample=44100,adelay=17540:all=1[b];
 [a][b]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=21.6[o]" -map "[o]" -ac 1 -c:a libmp3lame -q:a 2 qa/s4-set.mp3
ffmpeg -v error -y -i takes/s6l1-a.mp3 -i takes/s6l2-a.mp3 -i takes/s6l3-c.mp3 -filter_complex "
 [0:a]aresample=44100,adelay=1780:all=1[a];[1:a]aresample=44100,adelay=4460:all=1[b];[2:a]aresample=44100,adelay=6900:all=1[c];
 [a][b][c]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=12.3[o]" -map "[o]" -ac 1 -c:a libmp3lame -q:a 2 qa/s6-set.mp3
