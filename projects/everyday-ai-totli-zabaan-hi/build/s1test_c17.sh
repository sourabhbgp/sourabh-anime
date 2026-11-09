#!/bin/bash
# Scenes 1 and 2 C17: cues, mix with music M8, final level, picture, hyperframes render, technical QA. Run from anywhere.
# NOAUDIO=1 skips the mix (picture only). NOWHISPER=1 skips the word check.
set -e
ROOT=/Users/sourabh/Desktop/sourabh-anime; P=$ROOT/projects/everyday-ai-totli-zabaan-hi; A=$P/audio-s1-test
cd $A
python3 build_cues_s1test.py C9
python3 build_cues_s1s2C5_music.py C9 M8
python3 build_cues_s1s2C17.py
if [ -z "$NOAUDIO" ]; then
  (cd $ROOT && .venv-voice/bin/python $A/mix_s1test.py cues-S1S2C17M8.json ${NOWHISPER:+--no-whisper} | grep -v "ba ba ba" > $A/run-S1S2C17M8.log)
  # final level as the M8 mixes: C9 gain, then a light 4x oversampled limiter at -2.8 dBFS: the render lowers the audio about 0.7 dB and the AAC adds about 1.6 dB on the clack
  I=$(ffmpeg -hide_banner -nostats -i mix-S1S2C17M8.wav -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
  I=$(ffmpeg -hide_banner -nostats -i mix-S1S2C17M8.wav -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
  G=$(python3 -c "print(round(${TARGET:--13.9}-($I),2))")      # whole-film gain, same balance; the render lowers the audio a little
  echo "mix I $I LUFS, gain $G dB"
  ffmpeg -y -v error -i mix-S1S2C17M8.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=0.75:attack=1:release=150:asc=1:level=0,aresample=48000" -c:a pcm_s24le mix-S1S2C17M8-final.wav
fi
rm -rf $P/video-s1test-C17/assets/img
(cd $ROOT && lab/draw-test/.venv/bin/python $P/build/make_hf_s1test.py C17 --mid)
(cd $P/video-s1test-C17 && npx --yes hyperframes@0.8.78 lint && npx --yes hyperframes@0.8.78 render --quality high --output ../render/s1-test-C17.mp4)
(cd $ROOT && lab/draw-test/.venv/bin/python $P/build/qa_s1test.py C17)
