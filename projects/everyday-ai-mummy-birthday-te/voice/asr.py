#!/usr/bin/env python3
"""Whisper (large-v3-turbo q4, MLX) transcript of audio files. Usage: asr.py [--lang te] f1 f2 ..."""
import sys, json, mlx_whisper
args = sys.argv[1:]; lang = "te"
if args[0] == "--lang": lang, args = args[1], args[2:]
for f in args:
    r = mlx_whisper.transcribe(f, language=lang, word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo-q4")
    print(f, "|", r["text"].strip())
