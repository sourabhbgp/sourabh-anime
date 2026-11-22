# Brief: Hook audio fix, the snag becomes a slip (Darwaza)

Worker agent: never call the advisor. Do not commit. Skills: `reel-sound`, `sound-sfx-comedy` (timing only; sad reel,
never comic), `sound-mix`.

Sourabh changed the fall: no saree snag on the chair leg. She runs carelessly, excited, and her bare foot slips on the
smooth tiles. In `projects/darwaza-hi/audio/H/` (mix script `mix_h.py`, `timing.json`, `CREDITS.md`):
- Remove the cloth-snag sound. In its place, at the same moment (the snag mark in timing.json), a short bare-foot skid
  or squeak on polished tiles, then her weight going (a small breath catch is fine), into the glasses clatter and the
  thud exactly as now. Free sources only (Freesound CC0/CC BY etc.), generic User-Agent, credits updated.
- Change nothing else: same voice take, same bell, same timings, same muffled ending, same loudness.
- Rebuild `H-mix.wav` / `H-mix.mp3` (keep the old as `H-mix-v1-snag.wav`), rename the `snag` mark to `slip` in
  timing.json, update `listen.html` (note "v2: slip instead of snag"). Run the same gates as before.
Report in under 6 lines, with the file path. Then stop.
