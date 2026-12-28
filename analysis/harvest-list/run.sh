# From the project folder: sh analysis/harvest-list/run.sh WORK    Needs numpy, scipy, numba, matplotlib and ffmpeg with libvpx. About 45 minutes with two processes, under 3 GB each.
P="nice ${PY:-python3} -B"; A=analysis/harvest-list; W="$1"; export OMP_NUM_THREADS=1 NUMBA_CACHE_DIR="$W"; mkdir -p "$W"
$P $A/plant.py "$W" 0 > "$W/p0.txt"; $P $A/plant.py "$W" 1 > "$W/p1.txt"; cat "$W/p0.txt" "$W/p1.txt" | sort -n > $A/planted-list.txt
$P $A/rect.py "$W" planted 0 > "$W/rect0.txt" & $P $A/rect.py "$W" planted 1 > "$W/rect1.txt"; wait; cat "$W/rect0.txt" "$W/rect1.txt" | sort -n > $A/rect-planted.txt
$P $A/rect.py "$W" harvest > $A/rect-harvest.txt; $P $A/inside.py "$W" planted > $A/inside-planted.txt; $P $A/inside.py "$W" harvest > $A/inside-harvest.txt
$P $A/extra.py "$W" flat > $A/extra-flat.txt; $P $A/extra.py "$W" relief > $A/extra-relief.txt; $P $A/noisy.py "$W" > $A/noisy.txt; $P $A/figure.py "$W"
