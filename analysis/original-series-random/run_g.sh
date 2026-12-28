#!/bin/sh
# Run G: the graphics-card commands of gpu_commands_best.txt (items 1-5) on real_best.txt, one after another; run from this folder.
set -e
for i in 5 6 7 8 1 2 3 4; do
  build/gpu_search real_best.txt $(( (i-1)*268435456 )) 268435456 8250 raw marks_deep.txt > gpu_all_seeds_best_$i.txt; done
for i in 0 1 2 3 4 5 6 7; do
  build/gpu_search real_best.txt $((i*17179870)) 17179870 65536 tick marks_deep.txt > deep_tick_best_$i.txt; done
for o in 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ* '*0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ' 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789*' \
         '*ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789' 'ABCDEFGHIJKLMNOPQRSTUVWXYZ*0123456789'; do
  echo "== order $o"; build/gpu_search real_best.txt 0 137438953 8250 tick marks_deep.txt "$o"; done > gpu_orders_best.txt
for g in msvc ansi borland delphi minstd minstd48271 vb6; do build/lcg real_best.txt $g 4096 marks_lcg.txt; done > lcg_all_best.txt
echo "run G done"
