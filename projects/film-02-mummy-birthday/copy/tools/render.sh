#!/bin/zsh
# Render one 16:9 scene with a machine-wide lock: only one hyperframes render at a time (16 GB Mac).
# Usage (any cwd): copy/tools/render.sh <sid> [extra hyperframes render flags]
#   renders video/hosts/<sid>  ->  render/<sid>-wide.mp4
# Waits on the mkdir lock /tmp/film02-render.lock (holder's pid inside; a dead holder's lock is cleared).
# The lock is released on any exit (done, error, Ctrl-C).
set -u
sid=${1:?usage: render.sh <sid> [flags]}; shift
copy=${0:A:h:h}
host=$copy/video/hosts/$sid
[ -f $host/index.html ] || { echo "no host $host (run tools/to_wide.py $sid first)"; exit 1; }
lock=/tmp/film02-render.lock
waited=0
until mkdir $lock 2>/dev/null; do
  holder=$(cat $lock/pid 2>/dev/null)
  if [ -n "$holder" ] && ! kill -0 $holder 2>/dev/null; then
    echo "clearing stale lock (pid $holder gone)"; rm -rf $lock; continue
  fi
  (( waited % 30 == 0 )) && echo "waiting for render lock (held by ${holder:-?}: $(cat $lock/sid 2>/dev/null))"
  sleep 2; (( waited += 2 ))
done
echo $$ > $lock/pid; echo $sid > $lock/sid
trap 'rm -rf $lock' EXIT INT TERM HUP
mkdir -p $copy/render
cd $host && npx --yes hyperframes@0.8.78 render -o $copy/render/$sid-wide.mp4 "$@"
