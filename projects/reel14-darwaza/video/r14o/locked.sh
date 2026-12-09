#!/bin/bash
# run "$@" inside the shared r14m heavy-job lock (R14M-COMMON.md), always releasing it
until mkdir /private/tmp/r14m-heavy.lock 2>/dev/null; do sleep 15; done
trap 'rmdir /private/tmp/r14m-heavy.lock' EXIT
"$@"
