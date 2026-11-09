#!/bin/bash
# Scene 1 emotion test, A and B: audio, pictures, renders, technical QA. Run from anywhere.
set -e
ROOT=/Users/sourabh/Desktop/sourabh-anime; P=$ROOT/projects/everyday-ai-totli-zabaan-hi
cd $P/audio-s1-test
for v in ${@:-A B}; do
  python3 build_cues_s1test.py $v
  (cd $ROOT && .venv-voice/bin/python $P/audio-s1-test/mix_s1test.py cues-S1T$v.json ${NOWHISPER:+--no-whisper} | grep -v "ba ba ba" > $P/audio-s1-test/run-S1T$v.log)
  rm -rf $P/video-s1test-$v/assets/img
  (cd $ROOT && lab/draw-test/.venv/bin/python $P/build/make_hf_s1test.py $v --mid)
  (cd $P/video-s1test-$v && npx --yes hyperframes@0.8.78 lint && npx --yes hyperframes@0.8.78 render --quality high --output ../render/s1-test-$v.mp4)
  (cd $ROOT && lab/draw-test/.venv/bin/python $P/build/qa_s1test.py $v)
  [ "$v" = C ] && (cd $ROOT && lab/draw-test/.venv/bin/python $P/build/size_s1test.py $v)
done
