# sh analysis/harvest-year/run.sh PYTHON SCRATCH : the whole test, about 8 minutes, one process. PYTHON and SCRATCH as full paths. Needs the scenes in work/harvest-place/.
set -e; P=$1; S=$2; export OMP_NUM_THREADS=1; cd "$(dirname "$0")"; mkdir -p "$S"
$P -B prep.py "$S"; cp "$S/scenes.tsv" scenes.tsv
$P -B calib.py "$S" > calib.txt; $P -B gate.py "$S" dev > dev.txt; $P -B gate.py "$S" gate 3 25 B > gate.txt; $P -B why.py "$S" > why.txt
