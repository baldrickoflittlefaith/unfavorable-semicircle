# sh analysis/moved-rows/run.sh PY WORK    from the project folder. PY: Python with numpy, scipy, numba, Pillow, matplotlib. WORK: an empty folder. About four hours on one core.
# Put together afterwards; the lines were run one by one.
export OMP_NUM_THREADS=1; H=analysis/moved-rows; P="nice $1 -B"
$P $H/made.py > $H/made.txt; $P $H/moth.py > $H/moth.txt; $P $H/all.py $2 > $H/all.txt; $P $H/table.py $2 > $H/table.txt
$P $H/hits.py $2 > $H/hits.txt; $P $H/two_hits.py $2 > $H/two_hits.txt; $P $H/strip.py > $H/strip.txt; $P $H/parity.py > $H/parity.txt; $P $H/slant.py > $H/slant.txt
$P $H/list.py > $H/list.txt; $P $H/list.py check > $H/list_check.txt; $P $H/blind.py $2 > $H/blind.txt; $P $H/figure.py; sh $H/seeds.sh $2 > $H/seeds.txt
