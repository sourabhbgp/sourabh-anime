# Walk frames 2-6 through the chain: pose control (Muybridge frame) -> klein identity swap -> klein eye/skin fix.
M=/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/2caa4b98-391a-4751-9fc4-07ac921690ff/scratchpad/muybridge/cells
A=lab/walk-test/art
for n in 02 03 04 05 06; do
  python3 lab/walk-test/pose_cn.py $M/w$n.png cn-w$n 501 0.65 > $A/cn-log-$n.txt 2>&1 && echo "cn $n"
  python3 lab/walk-test/swap_id.py $A/cn-w$n.png sw-w$n 91 2>&1 | grep done
  python3 lab/walk-test/fix_face.py $A/sw-w$n.png fx-w$n 92 2>&1 | grep done
done
