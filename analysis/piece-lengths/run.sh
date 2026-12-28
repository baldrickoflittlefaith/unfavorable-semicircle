# bash run.sh PYTHON UNSTRETCHED GOLDEN EMPTYFOLDER : the steps in order. Written afterwards; not run from start to finish.
# UNSTRETCHED: the folder made by analysis/unstretched/run.sh. GOLDEN: the folder made by analysis/golden-source/run.sh. Needs ffmpeg, soundstretch, rubberband.
P="nice $1 -B"; U=$2; G=$3; O=$4; cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1
$P rules.py > table.txt                                                       # the rules and their predictions
$P joins.py $U own4 own15 form0 form1 > joins.txt                             # distance and fade; the range of places is too narrow for NEO
(for a in "own4 24" "neo 40" "form0 40"; do $P course.py $U $a; done) > course.txt   # the same in short parts
$P advance.py $U own4=5160 own15=5160 neo=5159.70 form0=5160 form1=5160 form2=5160 > advance.txt
($P golden_sign.py $G; $P golden_rate.py $G) > golden_rate.txt
for r in 1.7 1.8; do $P remade.py $U form0 100 $r $O; done; for h in 1 2 4; do $P remade.py $U form0 100 1.7 $O $h; done
($P choice.py $O re-form0-1.7 0 0; $P choice.py $O re-form0-1.8 0 0; $P choice.py $U neo -0.2967 570; $P choice.py $U form0 0 -90; $P choice.py $U form1 0 -10; for h in 1 2 4; do NR=1 $P choice.py $O re-form0-1.7-hf$h 0 0; done) > choice.txt
$P sqen.py > sqen.txt
$P runs.py $O $U/fdr.npy > runs.txt                                           # the installed programs
