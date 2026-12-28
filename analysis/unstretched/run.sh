# bash run.sh EMPTYFOLDER PYTHON      Everything in order. PYTHON needs numpy, scipy, matplotlib, torch with a graphics card; also ffmpeg, soundstretch, fluidsynth, espeak-ng. Written after the work was done: not run from start to finish.
# The searches read all 579 soundtracks: about 1.5 hours. Real memory was capped at 6 GB with systemd-run, because the graphics card's program can't start under ulimit -v.
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; W=$1; H=$(cd "$(dirname "$0")" && pwd); cd "$H"; p(){ systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0 nice "$PY" -uB "$@"; }; PY=$2
p restore.py $W                                                      # raw moves of the reader
p ../stretching/make.py $W sources                                   # ordinary sounds, for comparison
for n in neo form0 form1 form2; do p path.py $W $n > path_$n.txt; done
for n in neo form0 form1 form2; do p build.py $W $n; done > build.txt
p own.py $W make; for n in own4 own15; do p path.py $W $n; done; p own.py $W check > own.txt
"$PY" -B - $W <<'P'
import sys,subprocess,numpy as np; W=sys.argv[1]; o=open(W+'/own.tsv','w')
for n in ('neo','form0','form1','form2'):
    a=np.load(f'{W}/{n}.npy'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac',str(len(a)),'-i','-','-af','volume=0.25',f'{W}/{n}.flac'],input=a.T.astype('<f4').tobytes()); o.write(f'own-{n}\t{a.shape[1]/44100:.1f}\t{len(a)}\t0\t{W}/{n}.flac\n')
P
p search.py $W $W/own.tsv $W/hits_own neo form0 form1 form2; p search.py $W ../depth-elsewhere/list.tsv $W/hits neo form0 form1 form2; p summary.py $W/hits.tsv > search.txt
p speed.py $W ../depth-elsewhere/list.tsv $W/speed.tsv; p lines.py $W/speed.tsv > speed.txt; p speed_summary.py $W/speed.tsv | grep ALL >> speed.txt
p overlap.py $W > overlap.txt; p overlap2.py $W > overlap2.txt; p edges.py $W > edges.txt; p seams.py $W > seams.txt; p seams2.py $W > seams2.txt; p chain.py $W > chain.txt; p chain2.py $W > chain2.txt; p first35.py $W > first35.txt
p rows.py $W neo form0 form1 form2 greensleeves robotvoice saints joy fdr alsavoice > rows.txt; p file_checks.py $W > file_checks.txt; p picture.py $W form2-pictures.png; bash mp3.sh $W
