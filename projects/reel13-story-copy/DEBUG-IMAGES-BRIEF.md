# Debug: why image generation got slow (worker brief)

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes. Load the
`superpowers:systematic-debugging` skill and follow it: evidence first, no fixes before the cause is shown.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Do NOT kill or disturb other agents' running jobs.

## Symptom
Images via `scripts/codex_image.py` (Codex CLI `codex exec`, ChatGPT image model) took about 50 to 60 s each this
morning; since about 13:30 they take 5 to 15 minutes, with zero errors. At the peak about 36 `codex exec` processes ran
at once (10 codex_image.py runs from several agents, each --max-parallel 3 to 6). Sourabh asks: internet issue, or
something else?

## Evidence to gather
1. Every `codex-images.jsonl` in the repo modified today (`find projects -name codex-images.jsonl -newermt today`):
   for each call: start (time minus seconds), end, seconds, ok. Build one timeline; compute how many calls were in
   flight at each call's start; plot or table seconds vs concurrency and vs time of day. Does duration track
   concurrency, time of day, image size, refs count, or prompt length?
2. Network: latency and throughput to the endpoints Codex uses (check `~/.codex/config*` and the codex CLI for the
   host; e.g. `curl -w` timings to chatgpt.com / api.openai.com, DNS time, a download speed test from a neutral
   source), wifi signal (`networksetup`, `airport` if present). Is the network slow, or fine?
3. The Mac: CPU load, memory pressure, swap, disk, and each codex process's CPU and network use (`top -l 1`,
   `nettop -P -l 1` if allowed, `vm_stat`). Is anything local saturated? Are processes stuck idle (waiting on the
   server) or busy?
4. Codex CLI: version, any logs (`~/.codex/log*`, `~/.codex/sessions`), rate-limit or retry messages, the weekly
   usage reading the script prints. Look for 429/retry/backoff lines.
5. A controlled test, only when fewer than 12 calls are in flight: one small test image alone (a plain 1:1 prompt, no
   refs, output to a scratch folder outside the project), time it; then 3 at once; then (if quick) 6 at once.

## Output
`projects/reel13-story-copy/DEBUG-IMAGES.md`: the cause in one or two sentences with the evidence (numbers), what
is ruled out (network, Mac, errors), and the recommended setting (safe total parallel, any config change). Reply with
one line: the cause.
