# run.sh SCRATCH RECORD OTHER_RECORD PYTHON : the steps in the order in which they were taken. Written down afterwards; NOT run from start to finish as one script.
# RECORD: the sound of the public video of the record; OTHER_RECORD: another band's record of the tune. SCRATCH must hold the folder ours/.
S=$1; B=$2; C=$3; PY="nice $4 -B"; R=$(ls ../../one-offs/second-channel/RETIO*); H=$PWD; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
$PY align.py $R $B > align.txt; $PY align.py $R $B 300 700 1 >> align.txt; $PY align.py $R $C >> align.txt
($PY take.py $R $B 3810.67; $PY take.py $R $B 3810.67 10; $PY take.py $R $C 3810.67) > take.txt
$PY search.py $R $B $S/search.npz > search.txt                          # 20 minutes
$PY course.py $R $B 3810.67 $S/rest.npy > course.txt; $PY bytime.py $H $S/rest.npy $B > bytime.txt
for r in $B $C; do $PY copies.py $S/rest.npy $r 3810.67 $S/cop_$(basename $r).npz; done > copies.txt; $PY end.py $H $R $B > end.txt
$PY slide.py $S/rest.npy $B 3810.67 $S/slide.tsv > slide.txt; $PY fall.py $S/rest.npy > fall.txt; $PY straight.py $R 98 202 $S/straight.npz > straight.txt; $PY notes.py $H $S/straight.npz $B > notes.txt
$PY tempo.py $S/straight.npz $B 25 4 .4 4 1 > tempo.txt; (TAPE=1 $PY tempo.py $S/straight.npz $B 25 4 .4 4 1; TAPE=1 $PY tempo.py $S/straight.npz $B 25 4 .4 4 -1; $PY tempo.py $S/straight.npz $B 25 4 .4 4 -1) > tape.txt
o() { $PY ours.py $B 3810.67 $S/ours "$@"; }                             # our own mixes, controls only
for z in "f5 fall=5" "f0 fall=0" "f5t2 fall=5 falltempo=2" "f5tape fall=5 tape=1"; do o $z low=.8 prog=smooth long=1.0018 over=9; n=${z%% *}; $PY straight.py $S/ours/$n.npy 98 202 $S/st_$n.npz; done
($PY tempo.py $S/st_f5.npz $B 25 4 .85 1.2 1; $PY tempo.py $S/st_f0.npz $B 25 4 .85 1.2 1; $PY tempo.py $S/st_f5t2.npz $B 25 4 1.8 2.2 1; TAPE=1 $PY tempo.py $S/st_f5tape.npz $B 25 4 .7 1 1) > tempo_ours.txt
o c6 over=6 low=.8 prog=smooth long=1.0018 fall=5; o c12 over=12 low=.8 prog=smooth long=1.0018 fall=5; o c18 over=18 low=.8 prog=smooth long=1.0018 fall=5; o c12b over=12 order=mp3clip low=.8 prog=smooth long=1.0018 fall=5
o N over=12; $PY course.py $S/ours/N.npy $B 3810.67 $S/ours/N_rest.npy > course_N.txt; $PY copies.py $S/ours/N_rest.npy $B 3810.67 $S/cop_N.npz > copies_N.txt
$PY clip.py $R $S/ours/c6.npy $S/ours/c12.npy $S/ours/c18.npy $S/ours/c12b.npy > clip.txt
o j8a low=.8 prog=st1853 lowdb=0 long=1.0018 fall=5 over=12; o j8b low=.8 prog=st1853 lowdb=-6 long=1.0018 fall=5 over=12; o j4a low=.4 prog=st1853 lowdb=0 long=1.0018 fall=5 over=12; o n1 low=.8 prog=st1853 lowdb=-6 noise=2 long=1.0018 over=12; o n2 low=.8 prog=st1853 lowdb=-3 noise=2 noisest=1 long=1.0018 over=12; o n3 low=.8 prog=st lowdb=-9 noise=2 long=1.0018 over=12
$PY joins.py 1853 $R $S/rest.npy > joins.txt; $PY joins.py 1853 $S/ours/c12.npy $S/ours/j8a.npy $S/ours/j8b.npy $S/ours/j4a.npy $S/ours/n2.npy > joins_ours.txt; $PY where.py $R $S/rest.npy 1853 > where.txt
o fst fall=5 fallst=1 low=.8 prog=smooth long=1.0018 over=12; $PY straight.py $S/ours/fst.npy 98 202 $S/st_fst.npz; ($PY line.py $R $S/straight.npz 1853; for n in fst f5; do $PY line.py $S/ours/$n.npy $S/st_$n.npz 1853; done) > line.txt
$PY rest.py $S/rest.npy 3810.67 $B > rest.txt; bash others.sh $H $S $(dirname $C) > others.txt
for n in n1 n3; do $PY course.py $S/ours/$n.npy $B 3810.67 $S/ours/${n}_rest.npy; done
($PY saws.py $S/rest.npy $B 3810.67 .8 1 201 3490 3566; $PY saws.py $S/rest.npy $B 3810.67 .8 1 201 1840 1866; $PY saws.py $S/rest.npy $B 3810.67 .4 1 201 1840 1866; $PY saws.py $S/ours/n3_rest.npy $B 3810.67 .8 1 201 3490 3566; $PY saws.py $S/ours/n1_rest.npy $B 3810.67 .8 1 201 1840 1866) > saws.txt
$PY figure.py $R $S/straight.npz $S/cop_$(basename $B).npz $S/cop_$(basename $C).npz retio-rest.png
$PY sound.py $S/rest.npy 104 20 remainder.mp3
