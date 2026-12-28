export OMP_NUM_THREADS=1; ulimit -v 6000000; H=$(cd "$(dirname "$0")" && pwd)
nice $2 -IB $H/real.py 0 > $1/real.0 & nice $2 -IB $H/real.py 1 > $1/real.1; wait; sort -s -t$'\t' -k1,1 -k2,2n $1/real.0 $1/real.1 > $H/real.tsv
