#!/bin/sh
# run.sh PYTHON : the commands in their order. Written afterwards; not run from start to finish. Large files go to W in lib.py; relock.py needs restored.f32 of analysis/relock-inside
export OMP_NUM_THREADS=1; cd "$(dirname "$0")"; P="nice $1 -B"
$P look.py > look.txt; $P stripes.py > stripes.txt; $P lowpart.py; $P transfer.py > transfer.txt
$P clock.py plant > clock-plant.txt; $P clock.py real 1 13 16 32 45 15 > clock-a.txt; $P clock.py real 0 2 4 5 48 > clock-b.txt
$P clock2.py plant > clock2-plant.txt; $P clock2.py real 1 13 32 16 45 > clock2-a.txt; $P clock2.py real 5 0 48 2 4 15 > clock2-b.txt
$P relock.py > relock.txt; $P relock2.py > relock2.txt; $P noise.py filter.png > noise.txt; $P passage.py > passage.txt; $P cycles.py > cycles.txt
