#!/usr/bin/env bash
# Free disk after a reel is posted: delete regenerable build output, keep everything else.
# Deletes: untracked files in render*/, join-tmp*/, snap/ folders, and draft .mp4/.wav in out/
# (anything without "final" in the name, in out/ and its subfolders, plus *frames* dumps). Keeps: final MP4s, art, voice, music, sfx, cover,
# and every git-tracked file (scene code lives inside some render/ folders).
# Usage: clean_reel.sh projects/<reel>        (dry run: lists size only)
#        clean_reel.sh projects/<reel> --yes  (deletes; no Trash, cannot be undone)
set -euo pipefail
proj="${1:?usage: clean_reel.sh projects/<reel> [--yes]}"
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
[ -d "$proj" ] || { echo "no such folder: $proj"; exit 1; }
ls "$proj"/out/*final*.mp4 >/dev/null 2>&1 || { echo "no final MP4 in $proj/out: not cleaning"; exit 1; }

tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
find "$proj" -type d \( -name 'render*' -o -name 'join-tmp*' -o -name snap \) -prune > "$tmp/dirs"
while read -r d; do find "$d" -type f; done < "$tmp/dirs" | sort > "$tmp/all"
git ls-files "$proj" | sort > "$tmp/tracked"
comm -23 "$tmp/all" "$tmp/tracked" > "$tmp/del"
# drafts anywhere under out/ (reel six kept 3.8 GB of drafts in out/v5/), plus frame dumps; never a *final* file
find "$proj/out" -type f \( -name '*.mp4' -o -name '*.wav' \) ! -iname '*final*' >> "$tmp/del" || true
find "$proj/out" -mindepth 1 -type d -name '*frames*' -prune -exec find {} -type f \; >> "$tmp/del" || true

n=$(wc -l < "$tmp/del" | tr -d ' ')
size=$(tr '\n' '\0' < "$tmp/del" | xargs -0 stat -f%z 2>/dev/null | awk '{t+=$1}END{printf "%.1f GB", t/1e9}')
echo "$proj: $n files, $size"
[ "${2:-}" = "--yes" ] || { echo "dry run; add --yes to delete"; exit 0; }
tr '\n' '\0' < "$tmp/del" | xargs -0 rm -f
while read -r d; do [ -d "$d" ] && find "$d" -type d -empty -delete; done < "$tmp/dirs"
find "$proj/out" -mindepth 1 -type d -empty -delete
echo "deleted. now: $(du -sh "$proj" | cut -f1)"
