#!/bin/bash
# Scene 1 C8: cues, mix with music M8, final level, picture, hyperframes render, technical QA. Run from anywhere.
# NOAUDIO=1 skips the mix (picture only). NOWHISPER=1 skips the word check.
set -e
ROOT=/Users/sourabh/Desktop/sourabh-anime; P=$ROOT/projects/everyday-ai-totli-zabaan-hi; A=$P/audio-s1-test
cd $A
python3 build_cues_s1test.py C8
if [ -z "$NOAUDIO" ]; then
  python3 build_cues_s1s2C5_music.py C8 M8
  (cd $ROOT && .venv-voice/bin/python $A/mix_s1test.py cues-S1TC8M8.json ${NOWHISPER:+--no-whisper} | grep -v "ba ba ba" > $A/run-S1TC8M8.log)
  # final level as the M8 mixes: gain to -15 LUFS, then a light 4x oversampled limiter at -2.8 dBFS: the render lowers the audio about 0.7 dB and the AAC adds about 1.6 dB on the clack
  I=$(ffmpeg -hide_banner -nostats -i mix-S1TC8M8.wav -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
  G=$(python3 -c "print(round(-14.3-($I)+0.1,2))")
  echo "mix I $I LUFS, gain $G dB"
  ffmpeg -y -v error -i mix-S1TC8M8.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=0.724:attack=1:release=150:asc=1:level=0,aresample=48000" -c:a pcm_s24le mix-S1TC8M8-final.wav
fi
rm -rf $P/video-s1test-C8/assets/img
(cd $ROOT && lab/draw-test/.venv/bin/python $P/build/make_hf_s1test.py C8 --mid)
(cd $P/video-s1test-C8 && npx --yes hyperframes@0.8.78 lint && npx --yes hyperframes@0.8.78 render --quality high --output ../render/s1-test-C8.mp4)
(cd $ROOT && lab/draw-test/.venv/bin/python $P/build/qa_s1test.py C8)
