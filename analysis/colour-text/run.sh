# sh analysis/colour-text/run.sh WORK PYTHON      WORK: an empty folder; PYTHON: one with matplotlib and scikit-learn, for their photographs
# Put together afterwards; its lines were run one by one. The videos take 16 minutes, the photographs 2, the planted texts under 1.
set -e; W=$1; R=analysis/colour-text; F=/usr/share/fonts
gcc -w -O3 -march=native -shared -fPIC -o $W/pieces.so $R/pieces.c -lm
nice python3 -B $R/read.py $W/pieces.so $W/planted.tsv $W/planted.txt planted > $W/planted.log
nice $2 -B $R/read.py $W/pieces.so $W/natural.tsv $W/natural.txt natural > $W/natural.log
nice python3 -B $R/read.py $W/pieces.so $W/real.tsv $W/real.txt real > $W/real.log
python3 -I $R/summary.py $W/real.tsv $W/real.txt $W/natural.tsv > $W/results.txt
nice python3 -B $R/eye.py $W/pieces.so $W/real.tsv $W/natural.tsv > $W/eye.txt
nice python3 -B $R/tiny_text.py $F/liberation/LiberationSans-Regular.ttf $F/liberation/LiberationSerif-Regular.ttf $F/TTF/DejaVuSans.ttf $F/TTF/DejaVuSansCondensed.ttf > $W/tiny_text.txt
