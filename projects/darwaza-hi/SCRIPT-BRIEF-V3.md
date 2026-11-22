# Brief: script v3 from the approved story v3 (Darwaza)

Worker agent: never call the advisor. Do not commit. Load `.claude/skills/reel-script/SKILL.md` first.
Sourabh approved `projects/darwaza-hi/STORY-V3.md` (with `STORY-V2.md` for everything up to the fall) on 2026-11-22,
including: the new line "[laughs softly] Tumne kaha tha na... aake pehnunga."; "Kitne duble ho gaye ho, beta." back;
the last bell with "Bajne do, beta. Tum khao."; the call with no voice; the hook's cut-off "Sourabh? Aayi beta,
aay..."; his trimmed "[laughs] Mummy... itna bhaari sweater kaun pehnega?"; Scene 3a (no words); all v2/v3 cuts.

Rewrite `projects/darwaza-hi/script-roman.txt` as v3 in the same format as today (`[SPEAKER, mood, pace] text`,
`# SEE:`, `# BELL`, `# HOLD n`, `# LEAD n`, `# VOICE:` lines, scene headers `# ===== ... =====` with time ranges from
STORY-V3), every line and picture exactly as the story says, no new words beyond it, valid moods only (the TAG map
in `scripts/eleven_dialogue.py`; mood `plain` allowed). Keep the old file as `script-roman-v2.1.txt`. Add the floor
sound as a `[MUMMY, ...]` line written as broken first syllables per the story. No em-dashes, no Devanagari.
Then update `glosses.json` (English meaning for every line) and `page-intro.json` (sub: "script v3, from the
approved story v3, about 1:58"; notes: what changed from v2.1 in plain words), run
`python3 projects/darwaza-hi/make_script_page.py`, and reply with one line: the line count and the page path.
