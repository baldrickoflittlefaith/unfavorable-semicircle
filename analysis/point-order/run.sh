#!/bin/sh
# Repeats everything, from the project folder: sh analysis/point-order/run.sh   (about 25 minutes, one core). Needs scipy; PY can name another Python.
PY=${PY:-python3}; D=analysis/point-order; R=$D/results
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; ulimit -v 6000000; mkdir -p $R
go() { o=$1; shift; echo "$o"; nice -n 15 "$PY" -B "$@" > "$R/$o.txt" 2>&1 || echo "FAILED $o"; }
go main $D/orders.py $R/main.tsv main
go others $D/orders.py $R/others.tsv others
go tree $D/tree.py dual locus-piece fend-rest
go cube $D/cube.py dual locus-piece fend-rest
go cube-all $D/cube_all.py
go inside $D/inside.py
go strays $D/strays.py
go faces $D/faces.py
go tail $D/tail.py
go walls $D/walls.py
go walls-others $D/walls_others.py
go kd-again $D/kd_again.py
nice -n 15 "$PY" -B $D/figure.py
