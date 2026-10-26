# Lead (Beta) voice: an owned seed voice

Why: the lead becomes the brand, so his voice must be one nobody else has and that can leave ElevenLabs later.
Research: `docs/research/reports/Owned voice for the lead.md` (ElevenLabs output may never train another model,
so the voice's source must be made outside ElevenLabs; ElevenLabs may still render it as our own voice clone).

## Step 1 (2026-10-24): design candidates in VoxCPM2

- Model `openbmb/VoxCPM2` (Apache-2.0, 2B, lists Hindi), package `voxcpm==2.0.3`, torch 2.8.0 cu128, Modal L40S,
  weights cached on the Modal Volume `lead-voice-weights`. Text only: no reference audio from anyone.
- `lines.json`: 5 voice descriptions (base + A bright, B husky, C playful, D gentle, E grounded), a neutral line and a
  Hindi trap line (samajh, padhai, bhookh, ghar, thanda, doodh: schwa and aspirates), 8 new mood lines. Hindi is in
  Devanagari (VoxCPM2 reads romanized Hindi as English).
- `voxcpm_design.py::main`: descriptions x 6 seeds (1000 to 1005) on the two design lines; Whisper large-v3 transcribes
  each take back (Hindi CER) and pyin measures pitch (target ~170 Hz, between Papa and Mummy); the top 6 then speak the
  8 mood lines, cloned from their own neutral take with a style prefix. Output `out/` (local), settings in
  `out/results.json`.
- Seed reproducibility: torch/numpy seeds are set per call; VoxCPM2 says design "may vary between runs", so the kept
  take (the WAV) is the source of truth, not the seed.

Next: Sourabh picks by ear (numbered, blind) -> the winner's neutral take + transcript is archived as the identity
card -> (his approval, uses a voice slot) Instant Voice Clone in ElevenLabs -> blind test vs v3/v4.

## Step 1 result (2026-10-24): open model REJECTED on quality

- 30 VoxCPM2 designs: Hindi intelligible (Whisper CER 0 to 7% on the design lines) but age/pitch poorly controlled
  (6 of 30 came out female/child at 250-295 Hz, 18 of 30 Papa-deep at 105-130 Hz; 6 in Beta's 140-190 Hz range).
  Style control: with prompt_wav_path (continuation) the parenthesised style is SPOKEN; use reference_wav_path only.
- Sourabh listened (6 voices x 10 lines, next to Chinku on ElevenLabs v4): "no model is even close, ElevenLabs is
  the best now. I can't compromise on the quality." Decision: ElevenLabs stays the engine.

## Step 2 (2026-10-24): ElevenLabs Voice Design, round 2

- `eleven_ttv_v3`, guidance 5, 3 descriptions (d1 mid bright hero-dub, d2 warm husky, d3 bright energetic) x 3
  previews, seeds 1901/2002/3003; same 194-char Hindi preview text (happy, angry, laugh, sad). Settings and
  generated_voice_ids in `out/el-design/d*.json`; blind letters A to I in `out/el-design/blind-key.json`.
  Design previews cost ~0 credits (Starter, 2026-10-24). Pitch (pyin median): d1 170/190/167, d2 136/144/141,
  d3 225/168/197 Hz; Chinku on the same text ~212 Hz neutral.
- Listening page: https://claude.ai/artifact/RWEcthjNjEXoA3XcnDcR6F (Now = Chinku, A to I blind, Keep/Maybe/Drop).
- Next: save his top two (uses 2 of the 3 free slots; previews expire, so save soon), render the 10 lines of
  `lines.json` on eleven_v4, compare, lock one in `cast.json` with this recipe.
