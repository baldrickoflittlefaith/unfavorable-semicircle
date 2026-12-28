# The whole test.  From the project folder: bash analysis/loops/run.sh WORK PYTHON TORCHPYTHON
# WORK: an empty folder with 20 GB free, holding FOND.f32 and loop.f32 (made by analysis/fond-left/).  Written afterwards from the commands used one by one; not itself run from start to finish.
export LOOPS=$1 HE=$1/he OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; V=$2; T=$3; D=analysis/loops; mkdir -p $HE/f $HE/w
t(){ (ulimit -v 24000000; nice $T -B "$@"); }
# list.tsv: rows of 20 s or more of analysis/side-difference/list.tsv, sorted by length; short.tsv: the other rows; all3c.tsv: both and ctl3.tsv; slow.tsv: 300 s or more and ctl3s.tsv
$V -B $D/prep.py $1/list.tsv; $V -B $D/controls.py; $V -B $D/prep.py $1/ctl.tsv; t $D/returns.py ctl.tsv; t $D/returns.py
python3 -B $D/table.py > $D/returns.txt; python3 -B $D/segments.py > $D/segments.txt
python3 -B $D/layout.py 34b564a3:LB:600 c3b6a5e1:MC 8f75574e:MC:30 4ed4891b:MC 7e50c94f:MA:600 c11d30de:LA:30 > $D/layout.txt
$V -B $D/length.py $D/cases.tsv > $D/lengths.txt
$V -B $D/delays.py 7e50c94f M 0 5600 $(cut -d' ' -f2 $D/delays-holdout.txt | tr -d :) > $1/d.txt; mv $1/d.txt $D/delays-holdout.txt
python3 -B $D/ratios.py > $D/ratios.txt
$V -B $D/controls3.py $1/FOND.f32; $V -B $D/prep.py $1/ctl3.tsv; bash $D/step3.sh $T; bash $D/step3b.sh $T $V
$V -B $D/slow3.py $1/FOND.f32; $V -B analysis/harvest-elsewhere/prep.py $1/ctl3s.tsv 0 1; SPEEDS=8,32 t $D/loudness.py $1/loop.f32 $1/slow.tsv $1/loud_slow.tsv
python3 -B $D/summary3.py > $D/step3.txt; python3 -B $D/summary_slow.py >> $D/step3.txt; $V -B $D/figure.py $D/loops.png
