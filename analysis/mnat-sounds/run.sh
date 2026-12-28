# run.sh WORK PYTHON : the steps, from the project folder. Written down afterwards; NOT run from start to finish. WORK holds s21-*.wav, delock, redloc, retio, loyal and other/{h,r}*.wav,
# all 44,100 Hz mono (ffmpeg -i FILE -ac 1 -ar 44100; the records are the archive.org items in rivals.txt, at most 200 s). About 90 minutes on one core, under 1 GB.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; W=$1; PY="nice $2 -B"; D=analysis/mnat-sounds
$PY $D/lines.py $W > $D/lines.txt; $PY $D/search.py $W > $D/search.txt; $PY $D/place.py $W > $D/place.txt; $PY $D/tone_chance.py $W > $D/tone_chance.txt
$PY $D/rivals.py $W redloc retio loyal h2 h3 h4 r1 r2 r3 r4 r5 r6 r7 r8 r9 r10 r11 r12 r13 > $D/rivals.out
python3 $D/ticks.py > $D/ticks.txt; $PY $D/echo.py > $D/echo.txt; $PY $D/steps.py > $D/steps.txt; $PY $D/chords_after.py > $D/chords_after.txt; $PY $D/port_size.py > $D/port_size.txt; $PY $D/limit_node.py > $D/limit_node.txt
($PY $D/after_repo.py $W h1 h2; $PY $D/after_repo.py $W) > $D/after_repo.txt; $PY $D/figures.py $W
# failed attempts at the record's speed, kept: record_speed.py (first try), record_two.py (second)
