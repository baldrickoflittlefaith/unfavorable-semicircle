#!/bin/sh
# Test 5.   PY=... WORK=... sh analysis/rerun-pictures/run_c.sh
. analysis/rerun-pictures/env.sh; B=analysis/blends
$P $R/t5_inputs.py $WORK > $R/t5_inputs.txt
$P -I $B/2_blend_signs.py $R/t5_repeat.tsv one-offs/=viewer/composites/one-offs/jalvinsach.rgb one-offs/golden=viewer/composites/one-offs/golden.rgb one-offs/harvest=viewer/composites/one-offs/harvest.rgb MULc=$WORK/all.npz:MUL_noise_with_colour
for k in all lit mix_all mix_lit luck; do $P -I $B/2_blend_signs.py $R/t5_$k.tsv $k:=$WORK/$k.npz:'*'; $P -I $B/3_rank.py $R/t5_$k.tsv > $R/t5_$k.txt; done; $P -I $B/3_rank.py $R/t5_repeat.tsv > $R/t5_repeat.txt; date
