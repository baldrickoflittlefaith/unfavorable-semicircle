# bash runscan.sh WORK PYTHON : rules H, S, T on the five
p(){ nice "$PY" -B "$@"; }; S=$1; PY=$2; cd "$(dirname "$0")"
for n in fold rapid; do p scan.py $S $n > heights-$n.tsv; done
EVERY=10 TEVERY=30 p scan.py $S jalv > heights-jalv.tsv
for n in dual0_0 dual9_0; do EVERY=5 TEVERY=30 p scan.py $S $n > heights-$n.tsv; done
EVERY=5 TEVERY=30 p scan.py $S dual0_0 dual0_1 > heights-dual0_minus.tsv
EVERY=5 TEVERY=60 p scan.py $S harvest > heights-harvest.tsv
p controls.py $S > controls.txt; echo done
