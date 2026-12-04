# Reel 14 Darwaza: full script brief (story APPROVED by Sourabh 2026-12-04)

Never call the advisor. Load the `reel-script` skill first (and read its RUBRIC.md). Do not open projects/darwaza-hi
or branch reel/11-darwaza.

Source: `story/v4.md` (approved) + `story/NOTES-v4.md` (his later notes: scene 2 order, no "Mummy! Main aa gaya!",
small SCHOOL SHOES instead of chappals, scene 2 ends on a push-in on the shoes; they return in scene 8 and the last
picture). Keep his story and lines; improve only wording that is clearly unnatural, and list every wording change.

Write:
1. `script-roman.txt`: the voice script, romanized Hindi, one line per row, speaker + valid Eleven v3 mood tag (the
   TAG map in scripts/eleven_dialogue.py) + inline cues where a real person sighs, gasps, laughs, cries; `# SEE:` and
   `# HOLD n` for silent beats. Cast keys from brand/voice/cast.json (Mummy at 30/48/68: one voice, aged by delivery,
   or say if the cast has an older Mummy voice; Beta at 7, 25, 45: check cast.json for child and adult voices and
   propose; lane boys; office colleague is silent). No narrator anywhere, no CTA (decided later). Respect memories on
   tone: one steady tone per character per scene; heartbreak lines hesitant and voiced, not whispered; Mummy never
   adds to his guilt.
2. `SCENES.md`: the director's read Sourabh approves: per scene the place, who is in frame, the sound (bell, thud,
   lane, office hum, snow airport), and each line with its action and emotion; estimated time per scene and total
   (target 2:00 to 2:10, max 2:30).
3. Run the gates in the rubric adapted for a sad reel (no laughs, no AI moment, no CTA yet): do-not-repeat check
   against every projects/*/script-roman.txt, dashes, tum/aap, "Sourabh" once, numbers in English words.
   Then get ONE blind critic read from Codex via scripts/codex-ask.sh (read it for usage) on clarity, emotion per
   line and spoken-Hindi naturalness; fix only real flaws, list them in `SCRIPT-NOTES.md` with what you changed.
Reply only with the paths.
