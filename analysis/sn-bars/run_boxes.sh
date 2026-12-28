# bash run_boxes.sh TEMPFOLDER   (needs extract.py and prepare.py run first; 3 processes; about 10 minutes; BELT uses the bars only)
T=$1; gcc -O3 -march=native -ffast-math -o $T/boxes "$(dirname "$0")/boxes.c" -lm
for n in brother:3334 rate:5462; do m=${n#*:}; n=${n%:*}
  for i in 0 1 2; do nice $T/boxes $T/$n $((i*m)) $((i*m+m)) $T/$n.out$i & done; wait
  cat $T/$n.out0 $T/$n.out1 $T/$n.out2 > $T/$n.fit2; rm $T/$n.out?; echo $n done; done
