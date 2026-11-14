#!/bin/zsh
# Rebuild the whole film audio from the sources: hook parts, game, music cues, stems + mix + timeline, page, checks.
# Every step is deterministic (seeded). build/ is scratch (decode cache, levelled music cues) and can be deleted.
set -e
cd ${0:A:h}/..
PY=/Users/sourabh/Desktop/sourabh-anime/.venv-voice/bin/python
$PY scripts/hook_parts.py     # parts/: hook stems (null-tested against the posted hook.wav), swell, clang
$PY scripts/game.py           # src/synth/: our own game audio
$PY scripts/music_prep.py     # build/music/: levelled cues + the slowed theme (rubberband R3)
$PY scripts/build.py          # stems/, film-audio-v1.wav, timeline.json, clips/
$PY scripts/page.py           # listen.html (+ the posted reel's scenes for comparison)
$PY scripts/check.py          # build/CHECK.md
[[ "$1" == "--ast" ]] && $PY scripts/ast_check.py   # build/AST.md (slow: loads the classifier)
echo done
