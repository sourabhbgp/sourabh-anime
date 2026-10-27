// Live data for the Phase 2 page. Newest step first; republished as each image lands.
window.P2 = {
  status: "DONE: klein-v3 step 2500 approved by Sourabh and merged to main. It is the lead LoRA now. Open: Hugging Face backup needs a write token. Next: the YouTube intro redraws its face shots with v3.",
  updated: "2026-10-27 23:55",
  steps: [
    {
      id: "S102H",
      title: "Intro face shot S1-02h: today (left) vs klein-v3 step 2500 (right)",
      note: "Same intro job (reference panel, fit ref, prompt, seed 5, full HD); right adds the klein-v3 LoRA and uses the phase 2 master as the face reference.",
      items: [ { img: "img/T-S1-02h.jpg", big: true, label: "S1-02h: current film frame | klein-v3", verdict: "pending", notes: [
        "v3: wider jaw and fuller face, reads 19-20; the hair is black again (fixes the pending 'S1-02h hair brownish' note, only a few brown tips at the far right).",
        "Gold eye picture-left, brown right, both clear. Ringer collar right. Frozen grey world kept, he alone in colour, no glow.",
        "Weaker: skin a little more orange than the current frame; can be toned in the grade."] } ]
    },
    {
      id: "TEST",
      title: "klein-v3 vs klein-v1 (same prompt and seed)",
      note: "My pick: v3 step 2500 (best likeness to the master, the only step that keeps the gold eye at full-body size). Left: klein-v1, the lead LoRA today. Then klein-v3 checkpoints. Same prompt, seed 42, 4 steps, local Mac.",
      items: [
        { img: "img/T-chai.jpg", big: true, label: "chai: v1 (current lead) then v3 at steps 2500, 2000, 1500", verdict: "pending", notes: ["v3 (all steps): hair, strand and wider face match the master far better than v1; reads 19-20. Gold eye picture-left in all."] },
        { img: "img/T-sad.jpg", big: true, label: "sad: v1 (current lead) then v3 at steps 2500, 2000, 1500", verdict: "pending", notes: ["v3-2500: hair strand half covers the gold eye. v3-2000 and 1500: gold eye clear. v1 dull gold."] },
        { img: "img/T-laugh.jpg", big: true, label: "laugh: v1 (current lead) then v3 at steps 2500, 2000, 1500", verdict: "pending", notes: ["The prompt says eyes squeezed; every v3 step drew the brown eye as a white eye with no iris. A prompt problem, not a LoRA one: fixed below with no retrain."] },
        { img: "img/T-laughfix.jpg", big: true, label: "Laugh eye fix with v3-2500: as tested | LoRA weight 0.8 | prompt 'both eyes open with visible irises'", verdict: "ok", notes: ["Weight 0.8: a clean wink. Prompt fix: both eyes open, gold left, brown right. Rule for laugh shots: write 'both eyes open with visible irises' (or 'closed in happy arcs')."] },
        { img: "img/T-angry.jpg", big: true, label: "angry: v1 (current lead) then v3 at steps 2500, 2000, 1500", verdict: "pending", notes: ["All good. v3 face closer to the master; fists fine."] },
        { img: "img/T-fullbody.jpg", big: true, label: "fullbody: v1 (current lead) then v3 at steps 2500, 2000, 1500", verdict: "pending", notes: ["Only v3-2500 keeps the gold eye at full-body size (zoomed); 2000 and 1500 turn both eyes amber-brown. Outfit right in all."] }
      ]
    },
    {
      id: "SET",
      title: "The face set: 39 faces for klein-v3 (APPROVED by Sourabh)",
      note: "01 to 12 angles, 13 to 36 expressions (the same slots as the Z-Image v1 set), 37 to 39 extras (talking front, talking three-quarter, determined). All drawn from master-face-phase2.png unchanged, all checked at full size, upscaled to 1024 px. 11 ChatGPT images used (G0 wasted, G10 replaced one broken hand).",
      items: [ { img: "img/SET.jpg", big: true, label: "All 39, in order 01 to 39", verdict: "ok", notes: ["Eyes: gold picture-left in every front and three-quarter view; profiles show the right eye only.", "Captions: the v1 captions with the ringer tee instead of the collared shirt.", "Next after your OK: train klein-v3 on Modal (FLUX.2 klein 4B, klein-v2 settings, about 30 min, about US$1), then test against klein-v1."] } ]
    },
    {
      id: "G10",
      title: "G10. Fix for 35 plus three talking/determined faces",
      items: [
        { img: "img/35.jpg", label: "35", verdict: "ok", notes: ["Thinking, no hands (replaces the broken one)."] },
        { img: "img/37.jpg", label: "37", verdict: "ok", notes: ["Talking, front."] },
        { img: "img/38.jpg", label: "38", verdict: "ok", notes: ["Talking, three-quarter left, gold eye far (correct)."] },
        { img: "img/39.jpg", label: "39", verdict: "ok", notes: ["Calm determined."] }
      ]
    },
    {
      id: "G9",
      title: "G9. Scared, embarrassed, thinking, tired",
      items: [
        { img: "img/33.jpg", label: "33", verdict: "ok", notes: ["Scared."] },
        { img: "img/34.jpg", label: "34", verdict: "ok", notes: ["Embarrassed blush, looking away."] },
        { img: "img/35old.jpg", label: "35 (old)", verdict: "reject", notes: ["Hand on chin is broken at full size (fingers merge, stray knuckle). Redrawn in G10 with no hands."] },
        { img: "img/36.jpg", label: "36", verdict: "ok", notes: ["Tired and bored."] }
      ]
    },
    {
      id: "G8",
      title: "G8. Sad: quiet sadness, heartbroken, disappointed, lonely",
      items: [
        { img: "img/29.jpg", label: "29", verdict: "ok", notes: ["Quiet sadness."] },
        { img: "img/30.jpg", label: "30", verdict: "ok", notes: ["Heartbroken; zoomed: no tears."] },
        { img: "img/31.jpg", label: "31", verdict: "ok", notes: ["Disappointed, looking away."] },
        { img: "img/32.jpg", label: "32", verdict: "ok", notes: ["Lonely, head lowered; hair ends above the gold eye."] }
      ]
    },
    {
      id: "G7",
      title: "G7. Anger and annoyance: cold anger, sulk, irritated, eye roll",
      items: [
        { img: "img/25.jpg", label: "25", verdict: "ok", notes: ["Cold quiet anger, shadow over eyes."] },
        { img: "img/26.jpg", label: "26", verdict: "ok", notes: ["Sulky pout, side glance."] },
        { img: "img/27.jpg", label: "27", verdict: "ok", notes: ["Mildly irritated."] },
        { img: "img/28.jpg", label: "28", verdict: "ok", notes: ["Eye roll smirk."] }
      ]
    },
    {
      id: "G6",
      title: "G6. Surprise and anger: wonder, scare, confused, anger",
      items: [
        { img: "img/21.jpg", label: "21", verdict: "ok", notes: ["Amazed wonder, light blush."] },
        { img: "img/22.jpg", label: "22", verdict: "ok", notes: ["Startled scare; anime sweat drops (not tears), captioned."] },
        { img: "img/23.jpg", label: "23", verdict: "ok", notes: ["Confused, eyebrow up."] },
        { img: "img/24.jpg", label: "24", verdict: "ok", notes: ["Intense anger, shadow over the eyes, gold eye still visible."] }
      ]
    },
    {
      id: "G5",
      title: "G5. Happy and shock: smug, belly laugh, nervous laugh, shock",
      items: [
        { img: "img/17.jpg", label: "17", verdict: "ok", notes: ["Smug chuckle, half-lidded."] },
        { img: "img/18.jpg", label: "18", verdict: "ok", notes: ["Head-back belly laugh."] },
        { img: "img/19.jpg", label: "19", verdict: "ok", notes: ["Nervous sheepish laugh."] },
        { img: "img/20.jpg", label: "20", verdict: "ok", notes: ["Total shock."] }
      ]
    },
    {
      id: "G4",
      title: "G4. Happy: grins and laughs",
      items: [
        { img: "img/13.jpg", label: "13", verdict: "ok", notes: ["Ear-to-ear grin, teeth clean at full size."] },
        { img: "img/14.jpg", label: "14", verdict: "ok", notes: ["Mischievous grin."] },
        { img: "img/15.jpg", label: "15", verdict: "ok", notes: ["Loud laugh."] },
        { img: "img/16.jpg", label: "16", verdict: "ok", notes: ["Closed-eye happy grin."] }
      ]
    },
    {
      id: "G3",
      title: "G3. Angles: looking down, high, low, head tilt",
      items: [
        { img: "img/05.jpg", label: "05", verdict: "ok", notes: ["Head bowed, gold eye checked at full size."] },
        { img: "img/10.jpg", label: "10", verdict: "ok", notes: ["High angle, looking up at camera."] },
        { img: "img/11.jpg", label: "11", verdict: "ok", notes: ["Low angle, looking up and away."] },
        { img: "img/12.jpg", label: "12", verdict: "ok", notes: ["Head tilt, curious smile."] }
      ]
    },
    {
      id: "G2",
      title: "G2. Angles: profiles, back, looking up",
      items: [
        { img: "img/07.jpg", label: "07", verdict: "ok", notes: ["Profile left, only the brown eye (correct)."] },
        { img: "img/08.jpg", label: "08", verdict: "ok", notes: ["Profile right, only the gold eye (correct)."] },
        { img: "img/09.jpg", label: "09", verdict: "ok", notes: ["Back of head, ringer collar right."] },
        { img: "img/04.jpg", label: "04", verdict: "ok", notes: ["Chin up, looking up, smiling."] }
      ]
    },
    {
      id: "G1",
      title: "G1. Angles: front, neutral, three-quarter left and right",
      items: [
        { img: "img/01.jpg", label: "01", verdict: "ok", notes: ["Front calm half smile, same face and strand as the master."] },
        { img: "img/02.jpg", label: "02", verdict: "ok", notes: ["Neutral, mouth closed."] },
        { img: "img/03.jpg", label: "03", verdict: "ok", notes: ["Three-quarter left, gold eye is the far eye (correct)."] },
        { img: "img/06.jpg", label: "06", verdict: "ok", notes: ["Three-quarter right, gold eye near on picture-left (correct)."] }
      ]
    },
    {
      id: "G0",
      title: "G0. Master clean-up: REJECTED (Sourabh: the master is final, use it as it is)",
      note: "Strip, left to right: original master, then G0a, G0b, G0c, G0d. All four fixed the fringe and the jaw, but ChatGPT also shrank the eyes about 15% and removed the signature strand between the eyes. My pick: G0a (biggest eyes, mildest jaw change, closest to the face you confirmed). Pick one, or say keep the original.",
      items: [
        { img: "img/G0-compare.jpg", big: true, label: "Original master, then G0a to G0d", verdict: "reject",
          notes: [
            "Fixed in all four: fringe stops above the brows and the gold eye is clear; jaw wider and chin squarer, reads 19 to 20; neck lines soft; tee and collar right; gold eye picture-left in all.",
            "Lost in all four: eyes about 15% smaller and narrower; the single strand between the eyes is gone, which made the original look like him.",
            "G0a: closest to the original. G0b: a bit more jaw. G0c: squarest jaw, oldest. G0d: in between.",
            "If you keep the original master, I upload it as is and write the fringe and jaw fixes into each grid prompt."
          ] },
      ]
    },
    {
      id: "S2",
      title: "Step 2. The face set: 9 ChatGPT images, 36 faces",
      note: "Same 36 slots as the Z-Image v1 set (head and shoulders, plain beige, every angle and expression), redrawn from the new master in the ringer tee. Only the confirmed master is uploaded, unchanged; the old v1 images are NOT uploaded (old collared shirt, fringe over the gold eye, younger face), their expressions are written in words. Each panel is cropped, upscaled 4x (Real-ESRGAN) to 1024 px and checked at full size: eyes (gold picture-left), fringe clear of the gold eye, teeth, same face, no text.",
      table: [
        ["Image", "Panels", "Waits for", "Upload"],
        ["G0", "Dropped. The confirmed master is used unchanged.", "-", "-"],
        ["G1", "01 front calm half smile, 02 front neutral closed mouth, 03 three-quarter left, 06 three-quarter right", "nothing", "master-face-phase2.png as is"],
        ["G2", "07 profile left (brown eye only), 08 profile right (gold eye only), 09 back of head, 04 chin up looking up", "nothing", "master-face-phase2.png as is"],
        ["G3", "05 head bowed looking down, 10 high angle, 11 low angle, 12 head tilt curious", "nothing", "master-face-phase2.png as is"],
        ["G4", "13 ear-to-ear grin, 14 mischievous toothy grin, 15 loud laugh, 16 happy closed-eye grin", "nothing", "master-face-phase2.png as is"],
        ["G5", "17 smug chuckle, 18 head-back belly laugh, 19 nervous sheepish laugh, 20 total shock", "nothing", "master-face-phase2.png as is"],
        ["G6", "21 amazed wonder, 22 startled scare, 23 confused, 24 intense anger", "nothing", "master-face-phase2.png as is"],
        ["G7", "25 cold quiet anger, 26 sulky pout, 27 mildly irritated, 28 eye roll smirk", "nothing", "master-face-phase2.png as is"],
        ["G8", "29 quiet sadness, 30 heartbroken (no tears), 31 disappointed, 32 lonely", "nothing", "master-face-phase2.png as is"],
        ["G9", "33 scared, 34 embarrassed blush, 35 thinking, 36 tired and bored", "nothing", "master-face-phase2.png as is"],
        ["Fixes", "Bad panels redrawn together, 4 per image, at the end", "G1-G9", "master-face-phase2.png as is"]
      ]
    },
    {
      id: "S1",
      title: "Step 1. Confirm the face (confirmed by Sourabh 2026-10-27)",
      note: "The big one is the master. Small ones are for comparison only.",
      items: [
        { img: "img/M-phase2.jpg", big: true, label: "master-face-phase2.png", verdict: "ok",
          notes: [
            "Keeps: gold eye picture-left, brown eye picture-right, messy black hair, navy ringer tee with mustard collar, no glow.",
            "Caveat 1, age: the jaw is a narrow V that ends in a pointed chin; with the big eyes it reads about 17 to 18. Fixed in G0.",
            "Caveat 2, fringe: one strand touches the inner corner of the gold eye. Fixed in G0; the set never lets it cross the gold eye.",
            "Caveat 3, small file: 623 px. Redraws ask for crisp line art; panels are upscaled 4x before training.",
            "Neck lines look older than the face; softened in the redraws."
          ] },
        { img: "img/M-old.jpg", label: "Old master (phase 0, collared shirt)", verdict: "ref",
          notes: ["Rounder, bigger eyes, reads 15 to 16. This is why klein-v2 looked young."] },
        { img: "img/M-kleinv1.jpg", label: "klein-v1 today (current lead LoRA)", verdict: "ref",
          notes: ["Reads 19 but has drifted from every master: narrow eyes, a different fringe. v3 must beat this on likeness and keep the age."] }
      ]
    }
  ]
};
