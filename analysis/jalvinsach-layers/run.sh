# The whole test.  From the project folder: bash analysis/jalvinsach-layers/run.sh WORK PYTHON TORCHPYTHON
# WORK: an empty folder with 20 GB free.  Written afterwards from the commands used one by one; not itself run from start to finish.
# WORK/lw/list.tsv: every soundtrack (ID, seconds, channels, -, file), as made for analysis/harvest-elsewhere/, plus the two averaged tone recordings of analysis/harvest-map/ and analysis/voice-page/full-reading.mp3
W=$1; V="nice $2 -B"; T="nice $3 -B"; D=analysis/jalvinsach-layers; export OMP_NUM_THREADS=2
ffmpeg -v error -nostdin -i one-offs/second-channel/JALVINSACH-H1YIGZS9Ozs.webm -map 0:a:0 -ac 1 -f s16le $W/j.s16
$V $D/align.py $W > $D/align.txt; $V $D/values.py $W > $D/values.txt; $V $D/separate.py $W > $D/separate.txt; $V $D/edges.py $W > $D/edges.txt
$V $D/ends.py $W > $D/ends.txt; $V $D/handshake.py $W > $D/handshake.txt; $V $D/fill.py $W > $D/fill.txt      # fill.py replaces A and B of separate.py by the filled ones
$V $D/coherence.py $W > $D/coherence.txt; $V $D/loops.py $W > $D/loops.txt; $V $D/signs.py $W > $D/signs.txt; $T $D/selfspeed.py $W > $D/selfspeed.txt; $V $D/control.py $W > $D/control.txt; $T $D/speech.py $W > $D/speech.txt
$2 -c "import numpy as np,sys; from scipy.signal import resample_poly as r; [r(np.load(sys.argv[1]+'/%s.npy'%n).astype('f4'),147,160).astype('f4').tofile(sys.argv[1]+'/%s44.f32'%n) for n in 'AB']" $W
export LOOPS=$W/lw; $V analysis/loops/prep.py $W/lw/list.tsv; awk -F'\t' '$2<=9000' $W/lw/list.tsv > $W/lw/short.tsv; awk -F'\t' '$2>9000' $W/lw/list.tsv > $W/lw/long.tsv
for n in A B; do Q="1,48/44.1,.5,2,48/22.05,48/11.025,6,1.5,1.5224,1/1.5224,2.0503,1/2.0503" $T $D/known_waves.py $W/${n}44.f32 short.tsv $W/wave_$n.tsv; Q=1,48/44.1,.5,2 $T $D/known_waves.py $W/${n}44.f32 long.tsv $W/wave_$n.tsv; done
$V $D/wave_summary.py $W > $D/known.txt; $V $D/known_control.py $W; Q=1 $T $D/known_waves.py $W/ctlk.f32 short.tsv $W/kc.tsv
# by loudness: LOOPS=.. HE=(work folder of analysis/harvest-elsewhere) $T analysis/loops/loudness.py $W/A44.f32 LIST $W/loud_A.tsv, the same for B
$V $D/excerpts.py $W; $V $D/figure.py $W $D/parts.png
