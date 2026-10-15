#!/usr/bin/env bash
# Second brain: ask Codex (ChatGPT Plus login) a question, read-only, from the repo root.
# Usage: scripts/codex-ask.sh "question" [out.md]   (or pipe the question on stdin)
# Prints only Codex's final answer; also saves it to out.md if given.
set -euo pipefail
cd "$(dirname "$0")/.."
out="${2:-$(mktemp -t codex-answer).md}"
codex exec -m "${CODEX_MODEL:-gpt-6-astra}" -c model_reasoning_effort="${CODEX_EFFORT:-high}" \
  -s read-only --ephemeral -o "$out" "${1:--}" </dev/null >/dev/null 2>&1
cat "$out"
