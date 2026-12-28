. $S2_TMP/env.sh; export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True PY=python3
while pgrep -f "[s]traighten2/fine.py" >/dev/null; do sleep 5; done
A=analysis/straighten; N=$A/not-possible-2026-12-24
for q in "5 100 $A/season-5-old-program.csv" "7b 100 $A/season-7b-old-program.csv" "6 100 $N/season-6-old-program.csv" "10 100 $N/season-10-new-program.csv" "9 79 $N/season-9-new-program.csv" "1 28 $N/season-1-new-program.csv" "13 30 $N/season-13-old-program.csv" "3 26 $N/season-3-old-program.csv" "14 28 $N/season-14-old-program.csv" "11 14 $N/season-11-old-program.csv"; do set -- $q
  sh analysis/straighten2/run.sh $1:$2; nice $PY -B analysis/straighten2/pictures.py $1 $2 $3 > analysis/straighten2/season-$1-pictures.txt 2>&1; nice $PY -B analysis/straighten2/beside.py $1 $2 1; nice $PY -B -u analysis/straighten2/season.py analysis/straighten2/weights/net.pt $1 $2 widths > analysis/straighten2/season-$1-widths.txt 2>&1
done
