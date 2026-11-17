#!/bin/bash
# usage: locked.sh "label" cmd...   waits while anim/RENDER.lock exists, takes it, runs, frees it
LOCK=/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/RENDER.lock
label="$1"; shift
while true; do
  while [ -e "$LOCK" ]; do sleep 15; done
  if ( set -o noclobber; echo "qa45 $label $(date +%H:%M)" > "$LOCK" ) 2>/dev/null; then break; fi
done
trap 'rm -f "$LOCK"' EXIT
"$@"
