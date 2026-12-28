# The whole test.  From the project folder: bash analysis/overloaded-layers/run.sh WORK PYTHON TORCHPYTHON LIST AVERAGES
# WORK: an empty folder with 8 GB free.  LIST: every soundtrack, as for analysis/loops/.  AVERAGES: folder with avg_early.npz of analysis/harvest-map/average.py
# Written afterwards from the commands used one by one; not itself run from start to finish.
W=$1; D=analysis/overloaded-layers; export OMP_NUM_THREADS=2; v="nice $2 -B"
bash $D/decode.sh $W; bash $D/runscan.sh $W $2; python3 $D/summary.py > $D/summary.txt
$v $D/under_handshake.py $W > $D/under_handshake.txt; $v $D/separate.py $W > $D/separate.txt; $v $D/edges.py $W > $D/edges.txt
$v $D/second_route.py > $D/second_route.txt; $v $D/harvest_layers.py $W $5 > $D/harvest_layers.txt
$v $D/figure.py $W $D/layers.png; $v $D/excerpts.py $W > $D/excerpts.txt; bash $D/search.sh $W $4 $2 $3
