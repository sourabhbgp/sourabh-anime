# Brief: Scene 6 WALK + GATE OPENING with the video model on H100 (worker "vmwalk", Opus).

UPDATE 19:50 (Sourabh, OVERRIDES the rest): this is the ONLY job now and it is an important shot. The drawn approach is
DROPPED (walk67 closed; ignore its slot in the compare: make the compare v2 vs video model). Why: v2's separately drawn
poses get the legs wrong (left leg forward, then left again / no real left-right alternation). The video model must give
a real walk (left, right, left, right, feet planted) AND his hand pushing the gate open (end plate S6-01b = him at the
open gate, back to camera). Use the FAST path only: AniSora V3.2 on **H100** (never A100 or any slower model/GPU),
clips in parallel containers. Check the legs frame by frame: each step the OTHER leg comes forward.
 Never call the advisor. Do not commit.

Sourabh (2026-11-17): use the video model, H100, for the WALK (S6-01: him walking left on the wet lane to the closed
gate, start plate S6-01a, end plate S6-01b). Walks are an allowed video-model use; faces never come from the model.
Worker walk67 is finishing a DRAWN walk cycle in parallel (`anim/S6-S7/inbetweens/`, `ANIM-BRIEF-S6-S7-V3-WALK.md`);
the two get compared side by side and Sourabh picks.

Everything is built: `anim/S6-S7/moves/` (`prep.py`, `moves_i2v.py`, `composite.py`, `faces.py`, `hook.py`,
`compare.py`, READY.md) on the method that worked in `anim/S3/walk/` (AniSora V3.2 on Modal, first/last frame = the
approved plates, his figure only, clean plate + matte, Scene 1's lane pixels untouched, frames on twos, jitter check).

1. FIX FIRST (READY.md): each clip is written to the Modal volume / returned as soon as it finishes, so a stop keeps
   the finished clips.
2. Run ONLY the walk, on **H100**, 2 seeds in 2 parallel containers (one clip each). Timing: the walk lands on his
   step sounds in `audio/S6-S7/timing.json`, length as v2's walk window (~0.55 to 1.95 s of the scene, the latch 1.95).
3. Composite with `composite.py` (his figure only; background and light from the plates; his reflection on the wet
   road must move with him), check frame by frame (feet planted, no slide, no morph, no extra limbs, same face/size).
   Pick the better seed. One retry allowed if both fail.
4. Deliver: `anim/S6-S7/moves/walk/` frames + hook for `build_s6s7.py`, and `compare-walk.mp4` = THREE panels side
   by side: v2 (held poses), the drawn cycle (walk67's, if ready; else leave the slot), the video-model walk, the
   whole S6-01 shot with sound, plus a phone-size version. Write `moves/walk/REPORT.md` (cost, GPU, seconds, verdict).
   Do NOT render the full scene or the film.
Budget: stop and report past $5 of Modal. Time box 20 min (Sourabh is short on time): no polish rounds; one retry only if both seeds fail and time remains. Report in 4 lines.
