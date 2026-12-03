# Debug: why image generation got slow (2026-12-02)

## Cause

**OpenAI is throttling the account: the Codex server answers `429 Too Many Requests`, and Codex hides it by waiting
about 505 s and retrying (up to 5 times) instead of failing.** The image itself still takes 24 to 31 s, same as this morning; all the extra
minutes are spent waiting before the model gets to call image_gen. It started after about 240 images in under two hours
(11:00 to 12:50, peak 136 in one hour). It is not the internet, the Mac, the number of agents at once, or the weekly quota.

## Evidence

**1. The test call shows the 429 directly.** One plain 1:1 image, no refs, run alone by me at 15:05:08 with Codex debug
logging (`RUST_LOG`), while 10 other calls were in flight:

```
09:35:10Z INFO  responses_websocket: successfully connected to Responses WebSocket status=101
09:35:12Z WARN  codex_core::responses_retry: stream disconnected - retrying sampling request (1/5 in 504.999918625s)...
          sampling_error=exceeded retry limit, last status: 429 Too Many Requests
```

I stopped the test at 15:10 (during the 505 s wait) so it would not keep the account busy; the 3-at-once and
6-at-once tests were skipped for the same reason: while throttled they only add 429s.

**2. The time is lost before the model's first reply, not in the image tool.** Splitting every Codex session today
(733 sessions in `~/.codex/sessions/2026/12/02`):

| Started (IST) | Sessions | Never finished (killed) | First model reply, median (max) | Image tool, median | Whole call, median |
|---|---|---|---|---|---|
| 00:00 to 03:00 | 195 | 0 | 4 to 6 s (10 s) | 23 to 31 s | 38 to 43 s |
| 11:00 to 12:30 | 241 | 0 | 5 to 6 s (one 308 s at 12:50) | 24 to 29 s | 37 to 46 s |
| 13:30 | 119 | 102 | 497 s (1080 s) | 24 s | 376 s |
| 14:00 | 106 | 68 | 258 s (1444 s) | 29 s | 242 s |
| 14:30 | 48 | 26 | 278 s (991 s) | 31 s | 315 s |

The image model is as fast as this morning (24 to 31 s). Example: session
`01a235e9-2f87-7990-...` sent its request at 14:10:07, got the model's first reply at 14:34:12 (24 min), then the image
tool took 24 s and the final reply 4 s.

**3. Most calls since 13:30 never finished.** 200 of 273 sessions started since 13:30 got no answer and were killed
(by `codex_image.py`'s 600 s timeout, then retried as a new session). The jsonl logs record only the last, successful
attempt, so the true cost per image is larger than the logged `seconds`. 532 images logged today vs 733 sessions.

**4. Replies arrive in clusters on a ~10 minute rhythm** across unrelated agents: 13:44, 13:54, 14:04, 14:14, 14:24,
14:34, 14:44, 14:53 (plus 14:10, 14:20, 14:40). That is the 505 s retry backoff plus the 600 s kill-and-restart, not a
network fault.

**5. Duration does not track concurrency, refs, size or prompt length.** From the 532 logged calls:

| In flight during the call | Calls | Median s | p90 s |
|---|---|---|---|
| 0 to 2 | 49 | 50 | 89 |
| 3 to 5 | 183 | 51 | 224 |
| 6 to 8 | 98 | 50 | 243 |
| 9 to 11 | 88 | 46 | 142 |
| 12 to 14 | 86 | 45 | 75 |
| 15 to 20 | 28 | 43 | 52 |

Correlation of seconds with: in-flight count -0.05, refs 0.00, prompt length 0.00, time of day 0.28. Between 11:00 and
12:30 the agents ran 10 to 18 calls at once at 45 s each. After 13:30 even 1 to 4 at once took 5 to 10 min.

## Ruled out

- **Internet:** ping 1.1.1.1 avg 6.4 ms, 0% loss; chatgpt.com DNS 3 ms, TCP 7 ms, TLS 19 ms; codex endpoint answers in
  89 ms; download 127 Mbit/s, upload 78 Mbit/s (Cloudflare). en0 is wired (not on wifi), gateway 192.168.1.1.
- **The Mac:** load 4.3 on 10 cores, memory 69% free, disk 21 GB free; every `codex exec` sits at 0.0% CPU (idle,
  waiting on the server). Sampled stacks: all threads parked on condvars. Swap shows 4.4 GB used (old, not growing).
- **Errors:** none visible because Codex retries 429s silently; `rate_limit_reached_type` is null in all 1368 rate-limit
  readings. No other WARN/ERROR in Codex logs.
- **Weekly quota:** only 7% used (`plan: prolite`, window restarted 10:58 today, resets 2026-12-09 10:58). The 429 is a
  short-term limit that Codex does not report in `rate_limits`.
- **Local Codex lock or queue:** `queue_1.sqlite` empty; per-thread locks only. Processes keep opening fresh TLS
  connections to chatgpt.com every few seconds (retry traffic), so they are not stuck on a local lock.

## What makes it worse

- Every killed attempt (600 s timeout) starts a new session that sends a new request, so the account never goes quiet
  and the throttle never clears. Two agents run copies (`codex_image_long.py`, timeout 1500 s) which helps a little but
  still keeps requests coming.
- 10 runs from several agents each at `--max-parallel 3 to 6` burned through the budget fast between 11:00 and 12:50.

## Recommended setting

1. **Now:** stop starting new image jobs for 30 to 60 min so the account goes quiet, then run one test image. If it
   takes about 45 s, the throttle has cleared.
2. **Budget, not concurrency, is the limit.** Keep the whole project under about **90 images per hour** across all
   agents (the night run of 195 images in 3 h, max about 103 per hour, never tripped it; 136 in one hour did).
   Concurrency itself does not slow calls: a safe total is **6 calls at once across all agents** (one shared
   limit, not 6 per run), which already gives about 7 images a minute, faster than the budget allows anyway.
3. **Make the throttle visible in `codex_image.py`** (a change for the orchestrator to approve): run `codex exec` with
   `RUST_LOG=codex_core::responses_retry=warn`, watch its stderr for `429 Too Many Requests`, and on the first one stop
   all jobs and report "throttled, retry after N s" instead of waiting silently. Do not kill-and-retry on timeout while
   throttled: that only resends requests.
4. (Checked: not possible per call. The keys `stream_max_retries` / `request_max_retries` exist only on a model
   provider, and Codex refuses any override of the built-in `openai` provider: "Built-in providers cannot be
   overridden". Point 3 makes it irrelevant.) Original idea: lower Codex's own retry count for the wrapper call so a throttled call fails in seconds rather than after
   up to 5 x 505 s (check the exact config key in the Codex 0.169 docs before using it).

Scripts used (scratch): `tl.py` (timeline from jsonl logs), `phases.py` (session phase split), `run1.py` (debug test
call), in this session's scratchpad.

## Done (same day)

Points 1 to 3 are now in `scripts/codex_image.py`: shared 6-slot cap and 90-per-hour budget for every run on the Mac
(`~/.codex/codex_image_shared/`), 429 detection with a shared `throttled.json` pause, and `--timeout` (no more
`codex_image_long.py` copies). Tested offline with a stub `codex`; one real image at 15:55 took 32 s (throttle cleared, counted in the shared budget).
