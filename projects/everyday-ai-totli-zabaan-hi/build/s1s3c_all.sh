#!/bin/bash
# Scenes 1 to 3, version C (2026-11-04): Scene 1 C2 (render/s1-test-C2.mp4), Scenes 2 and 3 C (render/s2-s3-C.mp4) and the
# join (render/s1-s3-C.mp4) on ONE mix (audio-s1-test/mix-S1S3C.wav, Scene 1 identical to mix-S1TC2.wav). Run from anywhere.
# NOWHISPER=1 skips the Whisper pass.
set -e
ROOT=/Users/sourabh/Desktop/sourabh-anime; P=$ROOT/projects/everyday-ai-totli-zabaan-hi; PY=$ROOT/lab/draw-test/.venv/bin/python
HF="npx --yes hyperframes@0.8.78"
bash $P/build/s1test_all.sh C2
# (the joined cue builder now writes the C3 cues; the C2 joined mix mix-S1S3C.wav is kept as built)
cd $P/audio-s1-test
(cd $ROOT && .venv-voice/bin/python $P/audio-s1-test/mix_s1test.py cues-S1S3C.json ${NOWHISPER:+--no-whisper} | grep -v "ba ba ba" > $P/audio-s1-test/run-S1S3C.log)
(cd $ROOT && $PY $P/build/make_hf_s2s3c.py)
(cd $P/video-s2s3-C && $HF lint && $HF render --quality high --output ../render/s2-s3-C.mp4)
cd $P/render && ffmpeg -y -v error -i s1-test-C2.mp4 -i s2-s3-C.mp4 -i ../audio-s1-test/mix-S1S3C.wav \
  -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v]" -map "[v]" -map 2:a -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p \
  -r 30 -c:a aac -b:a 256k -ar 48000 -shortest s1-s3-C.mp4
cd $ROOT
for v in s2-s3-C s1-s3-C; do $PY $P/build/qa_s1test.py $v; done
$PY $P/build/size_s1test.py C2; $PY $P/build/size_s1test.py s2-s3-C
# ---- Scene 1 C3 (the drawn fall, his look) and the joined render/s1-s3-C3.mp4 (Scenes 2 and 3 picture reused: C3 only
# moves them 0.45 s later in the joined mix, which the concat absorbs)
(cd $ROOT && $PY $P/build/fall/assemble_fall.py)      # S1-07f1..f8 (upscale x4 into build/up/ if they change)
bash $P/build/s1test_all.sh C3
(cd $P/audio-s1-test && python3 build_cues_s1s3C.py)
(cd $ROOT && .venv-voice/bin/python $P/audio-s1-test/mix_s1test.py cues-S1S3C3.json ${NOWHISPER:+--no-whisper} | grep -v "ba ba ba" > $P/audio-s1-test/run-S1S3C3.log)
cd $P/render && ffmpeg -y -v error -i s1-test-C3.mp4 -i s2-s3-C.mp4 -i ../audio-s1-test/mix-S1S3C3.wav \
  -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v]" -map "[v]" -map 2:a -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p \
  -r 30 -c:a aac -b:a 256k -ar 48000 -shortest s1-s3-C3.mp4
cd $ROOT && $PY $P/build/qa_s1test.py s1-s3-C3 && $PY $P/build/size_s1test.py C3
# ---- Scene 1 C4 (his look with a push and lip flap; the drawn finger release) and the joined render/s1-s3-C4.mp4
(cd $ROOT && $PY $P/build/fall/make_beta_look.py && $PY $P/build/fall/make_release.py)   # S1-09g/09q + mouths, S1-10r1..r8
bash $P/build/s1test_all.sh C4
(cd $P/audio-s1-test && python3 build_cues_s1s3C.py)      # writes cues-S1S3C4.json (the C3 joined cues stay on disk)
(cd $ROOT && .venv-voice/bin/python $P/audio-s1-test/mix_s1test.py cues-S1S3C4.json ${NOWHISPER:+--no-whisper} | grep -v "ba ba ba" > $P/audio-s1-test/run-S1S3C4.log)
cd $P/render && ffmpeg -y -v error -i s1-test-C4.mp4 -i s2-s3-C.mp4 -i ../audio-s1-test/mix-S1S3C4.wav \
  -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v]" -map "[v]" -map 2:a -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p \
  -r 30 -c:a aac -b:a 256k -ar 48000 -shortest s1-s3-C4.mp4
cd $ROOT && $PY $P/build/qa_s1test.py s1-s3-C4 && $PY $P/build/size_s1test.py C4
