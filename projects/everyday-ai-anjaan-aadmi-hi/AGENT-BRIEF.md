# Reel nine "Anjaan aadmi": build the COMPLETE AUDIO, then stop

You work in the repo root /Users/sourabh/Desktop/sourabh-anime-reel09 (branch reel/09-anjaan-aadmi, a git worktree).
Project: projects/everyday-ai-anjaan-aadmi-hi/. Read CLAUDE.md first.
Newest skills are in /Users/sourabh/Desktop/sourabh-anime/.claude/skills/ (read only, do NOT write anything in that folder):
reel (step 4 Voice), reel-script, sound-sfx-comedy, sound-ambience, sound-mix. Read only the parts you need.

## The reel
A 25 to 30 second comedy short, hard maximum 30 s. New short format: one room, 3 or so frames, funny and SARCASTIC.
Beta wakes up at 2 PM. His parents treat him like a stranger or house guest, with a totally straight face. They never break character.
The joke: polite guest manners used on their own son. Sourabh picked this and likes it. Keep the plot and every beat.

Draft he approved (you may polish words for natural spoken Hindi and sharper sarcasm, never add beats):
- MUMMY, alarmed, second 0 (hook): Suniye! Ghar mein koi anjaan aadmi ghoom raha hai!
- PAPA, deadpan, behind his newspaper: Kaun hai?
- BETA, yawning, sleepy: Mummy, main hoon.
- MUMMY, peering, mock polite: Arre! Maaf kijiyega. Din mein kabhi dekha nahi na.
- PAPA, polite as to a guest: Aap kitne din rukenge?
- BETA, outraged: Papa!
- PAPA, back to the paper, polite: Aaye hain toh khana khaake jaiyega.

Note the polite aap/kijiyega register to him is the joke: keep it, the parents speak to him as to a stranger.

## Delivery (what matters most)
Sourabh: audio is the most important thing, "make it sarcastic, funny in expression". Mummy's alarm is fake and enjoyed. Papa is bone dry, never
shouting, never laughing. The sarcasm must be heard: a flat read or a warm friendly read fails. Comic pauses before the punchlines
(before "Aap kitne din rukenge?" and before the last line). Lines at natural comic pace, not slow. The last line must land clean with a beat of quiet after it.

## Hard rules
- Cast from brand/voice/cast.json: MUMMY, PAPA, BETA. No narrator, no spoken CTA, no AI line.
- Pipeline: scripts/eleven_dialogue.py then .venv-voice/bin/python scripts/split_take.py (see reel skill step 4). Write script-hi.txt and keep script-roman.txt in step.
- Mood tags must be valid: only tag lines that need it. Fix single lines, not whole takes, where possible. Try 2 to 4 takes of a weak line and pick by delivery.
- ElevenLabs credit budget for this job: at most 3,000 characters in total. Voices ONLY from ElevenLabs: never sound effects or music.
- Numbers, if any, in English. No em-dashes anywhere. No Devanagari in your final report or on the listening page (he reads romanized).
- Sound: quiet varied room sound, newspaper rustle on Papa's moves, perhaps one small comic button at the very end. Free sources or synthesized only (sound skills);
  list sources in media/sfx/CREDITS.md. No looped hum. Default: NO music under the dialogue, deadpan comedy needs silence. If a tiny music sting helps,
  it must be CC BY, not a track used in an earlier reel, and credited.
- Loudness about -15 LUFS, true peak under -1.5 dBTP. Check that Whisper hears every word.

## Review
One blind critic pass only, on the text and timing (scripts/claude_review.py with a short brief; use .venv-parler/bin/python): is it funny, is the sarcasm clear, is the hook instant. Fold real fixes only.

## Deliver, then STOP
- out/audio-v1.wav (complete mix, every line) and out/audio-v1.mp3.
- out/listen.html: a simple local page with one audio player and the romanized script with timings. Relative path to the mp3.
- media/voice/NOTES.md: takes kept, settings, credits used, sources.
- Your final report, short: length in seconds, LUFS, credits used, weak spots stated honestly.

Do NOT start storyboard, art or video. Do not commit, push or post. Heavy files stay untracked.

## For later stages (not now, recorded so it is not lost)
Sourabh 2026-11-05: comedy may use a few stickers and some motion design, not too many. Expressions must be funny and sarcastic.
Sourabh 2026-11-05: the son in this reel is the yellow-eyed lead from the 50K story (lab/poster-50k), not family Beta. Voice stays Chinku.
