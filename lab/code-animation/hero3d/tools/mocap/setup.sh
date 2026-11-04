#!/bin/sh
# One time: the MediaPipe package and the two model files (38 MB, Apache-2.0). Both stay out of git.
set -e
cd "$(dirname "$0")"
npm install --no-audit --no-fund --ignore-scripts
mkdir -p models
B=https://storage.googleapis.com/mediapipe-models
[ -s models/pose_landmarker_heavy.task ] || curl -fL -o models/pose_landmarker_heavy.task $B/pose_landmarker/pose_landmarker_heavy/float16/latest/pose_landmarker_heavy.task
[ -s models/hand_landmarker.task ] || curl -fL -o models/hand_landmarker.task $B/hand_landmarker/hand_landmarker/float16/latest/hand_landmarker.task
ls -la models
