# Script rubric: what "9/10" means

A 9 means no known flaw is left (an aim; the gate is section 3). It does not predict views (critic scores never have; part 1 went viral under 8.5).
Sourabh's read outranks every number here. Update this file when he overrules a score.

## 1. Gates (any fail: fix before scoring)

- Hard rules: no em/en dashes, "tum" not "tu", Mummy says "Beta", no private data, a real AI feature, length 2 min max.
- Mummy is never mocked; Beta (his avatar) stays likeable.
- Do-not-repeat check passed (every `projects/*/script-roman.txt`).
- The narrator speaks the closing ask with one comment question about the viewer's own life.
- Every line has its emotion; tags only where needed; silent beats written (`# HOLD`, `# SEE`).

## 2. Ten criteria (each 1 to 10, each score with its reason and the weakest line quoted)

| # | Criterion | How it is checked |
|---|---|---|
| 1 | Hook | First 3 s: face, conflict, a sound beat. Would a scroller stop? Why? |
| 2 | Clarity | Critic retells the story in two lines; lists every "wait, why?" moment. Each one costs a point |
| 3 | Laughs | List every laugh beat and its strength. A light reel needs 4+ real laughs, escalating, the biggest in the last third |
| 4 | Heart | The turn is an act or object, felt not said. Does anything move the reader? |
| 5 | AI moment | Natural reason, real feature, short. Critic states the useful tip in one line from memory |
| 6 | Share | Name who you would send it to and the line you would quote |
| 7 | Dialogue | Read aloud: real spoken Hindi, each character sounds like themself, no clipped lines |
| 8 | Economy | Every beat earns its seconds; name any beat cuttable without loss |
| 9 | Ending | Ends high with a short coda; the comment question is easy to answer |
| 10 | Fresh | Not our earlier reels, not the common meme as-is; what is new here? When Sourabh picked the premise, score the execution, not the premise |

## 3. The bar ("cleared" for Sourabh)

- All gates pass.
- Two blind critics with different lenses (an Opus agent as director; Codex via `scripts/codex-ask.sh` as viewer)
  score it. Every flaw raised by at least 2 of the 3 reviews (director, Codex, panel) is fixed.
- Critic scores plateau near 7 and move about 0.5 between rounds on noise alone (reel five, 2026-10-12), so the
  number is a guide, not the gate. Two revision rounds, then Sourabh sees it with the scores and the honest gap.
- A three-person audience panel (separate agents, each playing one: a mother about 30 with a small child, a son about
  25 living at home, a mother about 45 with a grown son) each retells it correctly, names a laugh line, and names
  someone to send it to, and rates it 8+ as a viewer. Any "I would scroll" with a reason is a fix.
- A critic never scores its own fix; re-score blind after changes.
