# The whole test, written afterwards from the steps taken one by one; NOT run from start to finish. From the project folder: bash analysis/regular-steps/run.sh WORK PYTHON
# WORK: an empty folder (4 GB). PYTHON needs numpy, scipy, numba and matplotlib. About 45 minutes, one process.
W=$1; D=analysis/regular-steps; PY="nice $2 -B"; export OMP_NUM_THREADS=1 NUMBA_CACHE_DIR=$W/nb; mkdir -p $W/pcm $W/rar $W/avg $W/nb; A=archive-org/unfavorable-semicircle-archive; N="Unfavorable Semicircle Archive"; Y="$N/Second YouTube"
nice 7z e -y -bso0 -bsp0 -mmt1 -o$W/rar "$A/$N.rar" "$Y/BROTHER series/♐BROTHER 3.mp4" "$Y/BROTHER series/♐BROTHER 9.mp4" "$Y/BROTHER series/♐BROTHER 23.mp4" "$Y/BROTHER series/♐BROTHER 30.mp4" "$Y/♐BRILL 49999.mp4" "$Y/♐HARVEST.mp4"
d(){ nice ffmpeg -nostdin -v error -y -threads 1 "${@:3}" -i "file:$1" -map 0:a:0 -f f32le $2 </dev/null; }
for n in 0 1 2 3 5 6 9 10 13 17 23 30; do d "$(ls archive-org/unfavorablesemicircle_201912/youtube2/♐BROTHER\ $n-*.webm | head -1)" $W/pcm/b$n.f32; done
for n in 3 9 23 30; do d "$W/rar/♐BROTHER $n.mp4" $W/pcm/b$n-mp4.f32; done
d "one-offs/second-channel/♐BRILL 49999-D9X9r2QYFlc.webm" $W/pcm/brill.f32; d "$W/rar/♐BRILL 49999.mp4" $W/pcm/brill-mp4.f32
I="one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm"; M="$W/rar/♐HARVEST.mp4"
for q in "h1 13470 1560" "h2 20970 1560"; do set -- $q; d "$I" $W/pcm/$1.f32 -ss $2 -t $3; d "$M" $W/pcm/$1-mp4.f32 -ss $2 -t $3; done
for q in "h3 24280 210" "h4 28000 1500" "h5 3000 1500" "h6 16000 1500"; do set -- $q; d "$I" $W/pcm/$1.f32 -ss $2 -t $3; done
for w in first second; do d analysis/harvest-map/harvest-tone-recording-$w-averaged.mp3 $W/avg/$w.f32 -ar 44100; done
for s in frames noframes pulses order harvest seconds grid turned; do $PY $D/$s.py $W/pcm > $D/$s.txt; done
$PY $D/grid.py $W/pcm brill-mp4 > $D/grid_mp4.txt; $PY $D/brother.py $W/pcm $W/avg > $D/brother.txt; $PY $D/figures.py $W/pcm      # beats_first.txt: beats.py PCM h1 1 0 30 1500, and the same for h2, and brill 2 0 0 1320 and brill 2 1 0 1320
