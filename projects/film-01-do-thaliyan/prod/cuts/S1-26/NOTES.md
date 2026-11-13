# S1-26 NOTES (GIF approach headless, built by the wave 2 cut builder)
- Start 2026-11-13 20:46:00, end 2026-11-13 21:13:31.
- Images: 2 of 2 budget (sheet1-raw.png: stand, 2 fly-in, landing flare, 2 fly-out; sheet2-raw.png drawn on a template
  of the stand cell: peck down, peck half, hop, take-off crouch, alert, unchanged). Logged in codex-images.jsonl. Quota 12%.
- Focus: the sparrow lands, pecks the grain, flies off left. Every frame: one bird, legs joined, feet on the mat,
  never in the plate, never on the wet ring (the f65 crouch wing tip only reaches the ring's edge).
- Method per moving part: bird on the mat = layer `bird` (stand, peck down, hop, crouch, alert; one shared box,
  shifted as a whole by (-100, -30) plate px so the body sits on the card box: master x 1263-1438, y 729-849).
  Bird in the air = layer `fly` (in A, in B, flare, out A, out B), drawings on twos, place per frame along the path
  (in from upper left over the lota, out back up-left past the post; off at f71). Shadow = multiply layer per ground
  pose (L.shadow). Grain = code (one rice grain at the peck-down beak tip, master 1240, 841; gone at f62).
  Mist = two code noise layers in the far yard only (not on the post, the verandah or the plate) cross-dissolving.
  Dust = kit. Grade warms 3% (multiply op 0 to 1). Push 1.00 to 1.08 centred, linear, flat. Fade up left to the assembly.
- Timing: plate alone f0-35; fly in f36, 38, land flare f40; stand f42; pecks f44-55 (down/up alternating, alert look
  at f53); hop f56; pecks f58-64 (grain eaten f62); crouch f65; out f67, 69; gone f71; plate alone to f83.
- Own pieces (library lacked them), in this folder: prep.py (3x2 sheet template and cutting), build.py (bria-rmbg
  mattes on 3x upscaled bird crops: isnet-anime found about 1% of the bird, the difference matte lost brown wing
  over the brown mat; feather pinholes under 40 px closed), birdmatte.py (tried, not used). The half-peck cell was
  dropped: its matte took a piece of the mat roll and cleaning it cut the legs. Pecks alternate peck down and stand
  (2 drawings, as the card asks).
- cutcheck: PASS format, length, black, flash, duplicate, dropped, planned swaps, matte, registration, one base,
  tone, held slide, print, plate outside mattes. Both bird layers are marked free: a sparrow pose tips or lifts
  the whole small body, so there is no held line art to register. NOT GREEN: centroid (pecks 0.126-0.128 vs 0.12,
  hop 0.26, landing 0.15) and scale (crouch with open wings 2.57x). These are the bird's real action; the picture
  wins (eye check on 1:1 crops and the strip in chk/). Orchestrator call.
- S1-41: not changed. It has no added mist and no grade; its card wants thinner mist than S1-26, which it already is.
  Not adjacent to S1-26, so the 3% warm end grade needs no match.
- Eye check (10 questions on crops and strip): same bird and size across drawings (small chestnut shade shuffle between
  sheet 1 and sheet 2, accepted as S1-17); plate, lota, ring, post exactly the master; no food in the plate, no
  second bird; legs joined, feet on the mat; no ghost at the fly/ground handovers (f42, f67).
