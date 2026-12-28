# bash run.sh PYTHON FOLDER : every quick test in both orders, results in FOLDER/out. FOLDER holds the copies made by copies.py and work-folder.sh. Project folder: the current one.
PY=$1; F=$(cd "$2" && pwd); mkdir -p "$F/out"; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() { # name, folder, command
  local s=$SECONDS; (ulimit -v 3000000; cd "$2" && nice -n 19 timeout 600 "${@:3}") > "$F/out/$1.txt" 2> "$F/out/$1.err"; echo "$1 exit $? $((SECONDS-s)) s"; }
one() {
  o=$1; P=$F/$o; H=$F/hunt-$o/hunt
  run $o-which $P $PY analysis/original-series/which_order.py
  run $o-letters $P $PY analysis/letters-page/draw.py
  run $o-random $P $PY checks/letters/letters_as_random.py analysis/videos.csv
  run $o-stats $H/letters $PY stats.py .
  run $o-sep $H/letters $PY sep.py .
  run $o-bits $H/letters $PY bits.py .
  run $o-anag $H/letters $PY anag.py .
  run $o-special $H/letters $PY special.py .
  run $o-battery $H/pictures $PY battery.py
  run $o-b2 $H/pictures $PY b2.py
  run $o-dots $H/pictures $PY dots.py
  for x in breaks restart widths together; do run $o-$x $P $PY analysis/original-series/parts/$x.py; done
  run $o-measure $P $PY analysis/original-series-page/measure.py
  run $o-rows $P $PY checks/original-series/season_rows.py analysis/videos.csv
  run $o-check7 $P $PY checks/season-7/restart.py analysis/videos.csv
  run $o-seasons $P $PY analysis/mnat-round13/seasons.py
  run $o-shapes $P $PY analysis/skill-share/shapes.py
  for x in s4 orders var2 gaps2; do run $o-$x $H/creator $PY $x.py; done
  run $o-drift $H $PY drift.py .
  run $o-seven $P $PY analysis/mnat-repo/first/seven_letters.py . analysis/mnat-repo/first/voice_lengths.tsv
}
one OLD & one NEW & wait
# Not part of this file: small.py, neighbors.py, seconds.py, rows.py, twice.py, figures.py and files.py, and the programs of analysis/original-series/merge, run in FOLDER/OLD and FOLDER/NEW.
