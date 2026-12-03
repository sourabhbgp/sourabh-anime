#!/bin/zsh
# render every changed scene (never overwrites: skips one that exists)
cd ${0:A:h}
L=(hook-c s1 b-s2 s3 s4 b-s5 b-s7 s8); [ $# -gt 0 ] && L=($@)
for s in $L; do
  o=out/te-$s-v2.mp4
  [ -e $o ] && { echo "skip $o (exists)"; continue; }
  (cd r-$s && npx --yes hyperframes@0.8.78 render --quality high --output ../$o 2>&1 | grep -E "rendered in|Error|error|failed" ) || echo "FAILED $s"
done
echo ALLDONE
