# S7 kitchen in-betweens ready (worker kib, 2026-11-17), waiting for Sourabh's yes

Page: http://localhost:8771/S6-S7/kitchen/inbetweens.html; preview `kitchen-ib-preview.mp4` (9.0-12.6, v3 mix, twice).
Order: P1 > IB-r1 > IB-r2 > P2 > IB-b1 > IB-b2 > P3. Codex in-place edits (4 jobs, one each, no redraw needed, quota 47%).
Build: `ib/make_jobs.py` (prompts + physics block), `ib/build_ib.py` (register, arm-only mask, one room, lip charts).

Changes from the brief (and why):
- The brief says four in-betweens but lists three. Added IB-b1 (potato lifted, ladle off
  his wrist) because the bite is the longest move.
- IB-r2 is an edit of P2-reg (not P1), IB-b2 of P3-reg: from P1's upright body his arm cannot reach the kadhai; this
  way the body change rides the action (10.75, 11.54) and the tap and bite contacts change only the arm.
- IB-b2: his mouth + chin come from the drawing (the potato leaves his lips); eyes, brows, hair locked to P3.

Checks (full size, hand crops 3x in `ib/diag/hands.png`):
- IB-r1: his right hand mid-air palm down (back seen), his left hand flat on the granite top; her ladle in her right hand, bowl in the kadhai. Pass.
- IB-r2: his right fingers among the potatoes; ladle raised about a hand above his wrist, in her right hand; his left hand flat on the counter. Pass.
- IB-b1: potato pinched in his right hand above the rim; ladle lifting off, in her right hand. Pass.
- IB-b2: potato in his right hand below his chin; ladle bowl going into the kadhai, in her right hand. Pass.
- Room: pixel-identical to P1 outside the people zone in all 86 frames (max diff 1; only IB-r2's raised hand crosses the wall).
  Inside the holds only the mouths change.
- Known small: the existing himP1 "closed" mouth state leaves a faint old jaw-line dash right of his chin (P1 hold
  10.21-10.75, from the v2 mouth set, not new).
