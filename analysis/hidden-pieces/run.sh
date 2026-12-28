# The steps in the order in which they were taken. Written down afterwards; NOT run from start to finish as one script.
# The scripts expect the scratch folder named in S (paths of it are written in follow.py, lines_all.py, reach_real.py, table.py).
S=SCRATCH/hidden-pieces; PY="nice python3 -B"; R=$S/record/song.webm
$PY sounds.py > sounds.tsv                                   # the list of long soundtracks
$PY scan.py $S/scan; $PY hits.py $S/scan > rates.txt         # M, R, B on up to 120 stretches of 30 s of every side
$PY own.py $S/own; $PY own_show.py > own.txt                 # our own changed sounds, controls only
bash follow_all.sh "$PY" > follow.txt                        # piece by piece, for every single line
$PY foldp.py one-offs/retio 0 1853; $PY whole.py one-offs/retio 0 23.4 24.2
$PY constants.py OWN $S/own > own_constants.txt; $PY constants.py > constants.txt      # stopped after 124 lines, see CHECKS.txt
# RETIO and its record: sound of the public video linked on the RETIO page, and three other bands' records from archive.org
$PY record.py one-offs/retio 0 $R; LAYERS=layers_retio.txt $PY layers.py one-offs/retio 0 $R; $PY against.py; $PY subtract.py; $PY remake.py; $PY remake2.py $S
$PY foldp.py one-offs/wingset 0 1853 926.5 5160; $PY whole.py one-offs/wingset 0 23.4 24.2; $PY peaks.py one-offs/wingset 0 6 60; $PY free.py one-offs/wingset 0
$PY lowered.py $S/own_lowered.wav 0 $R; for r in $R $S/record/other1.mp3 one-offs/delock one-offs/love; do $PY lowered.py one-offs/wingset 0 $r; done
$PY across.py one-offs/sqen 0 3839.4; $PY across.py one-offs/lanyard 0 5292
$PY lines_all.py constants.txt lines_all.txt constants2.txt  # no list of lengths; and the rest of constants.py
$PY whole.py one-offs/bering 0 16.3 16.5; $PY phase.py one-offs/bering 0 2690 20
$PY bins.py one-offs/retio 0 1853                            # and the others in bins.txt
$PY reach_real.py reach_real.tsv; $PY table.py               # the reach on every sound; the table
$PY figure.py joins.png layers_retio.txt
