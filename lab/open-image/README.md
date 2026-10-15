# Open image models on the MacBook (2026-10-15)

Free, local, no daily cap. Runner: mflux (MIT), installed with `uv tool install --python 3.12 mflux`.
Models (Hugging Face cache, about 28 GB): `OsaurusAI/Z-Image-Turbo-mflux-8bit` (new images, Apache 2.0) and
`mflux-community/flux2-klein-4b-mflux-q8` (edits with up to 4 reference images, Apache 2.0).
Tests: `run_tests.py tests-*.json` (images in `out/`, times in `out/results.jsonl`, both local only).
Results page: https://claude.ai/artifact/TtHka2p7JyEcu74oG6ERAS

- Speed on M5 16 GB: edit about 60 s (90 s with two references), new image 55 to 100 s. Peak memory 10 GB
  (edit), 7.5 GB (Z-Image text), 14 GB (Z-Image from an image: risky, shrink refs to 1344 px first).
- Strong (edit model): copy a panel, change expression, day to night, side view, swap or remove a prop,
  recolour one garment, cast from sheets into a new place (family sofa, kitchen), long prompts.
- Prompt rules that fixed failures: say what changes AND what stays ("only the dupatta, the kurta stays
  cream"); say where an object goes ("left arm hangs empty, only one phone"); for a new camera angle give each
  character as a separate reference instead of the two-person panel (otherwise it duplicates people); name the
  skin colour with a hex or it drifts lighter; for a 19-year-old say "adult proportions, seven heads tall".
- Weak: anime restyle (edit model barely changes style; Z-Image at strength 0.35 works but faces drift),
  story chains (action given to the wrong person), full-body Sourabh face small and plain.
- Z-Image strength: 0.7 near copy, 0.5 same layout redrawn, 0.35 restyle, 0.3 new scene.
- Next: a LoRA per character (mflux-train) from about 20 approved images, so faces never drift.
