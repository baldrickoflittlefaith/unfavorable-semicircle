#!/bin/sh
# run.sh WORK SCRATCH PY TORCH : the steps in order, from the project folder. Written afterwards; not run from start to finish. About 90 minutes with a graphics card, 45 GB in WORK. Files are data and never run.
# SCRATCH: the folder with the files held (broad-program, program-files, brine-rows/dl, brine-cef/dl, ue4, unreal-work, belt-unreal, hull-blueprint, lockico, lockright) and with sn-clock, harvestbytes and program-files/slimv. PY: python with numpy, scipy; TORCH: python with torch.
W=$1; S=$2; P="nice $3 -B"; T="nice $4 -B"; D=analysis/files-on-sounds; export VOX_SO=$W/vox.so OMP_NUM_THREADS=2
gcc -O2 -shared -fPIC -o $W/vox.so analysis/program-files/vox.c
nice python3 -I -B $D/corpus.py $W/c $S/broad-program $S/program-files $S/brine-rows/dl $S/brine-cef/dl $S/ue4 $S/unreal-work $S/belt-unreal $S/hull-blueprint $S/lockico $S/lockright
$P $D/dedup.py $W/c $W/d; $P $D/packed.py $W/d $W/e
$P $D/pieces.py $W $S $W/d; $T $D/seek.py $W/e $W $W/r.npz; $P $D/judge.py $W/c $W/e $W $W/r.npz $D/table.tsv > $D/table.txt; $P $D/cover.py $W/c $W/e $W $W/r.npz > $D/cover.txt
$P $D/second.py $W; LOGN=17 $T $D/seek.py $W/u $W/two $W/two/r.npz; $P $D/own.py $W analysis/season15/files/genuine-files.tsv $S/ue4/stock.txt $S/ue4/urls.txt > $D/own.txt; $P $D/kinds2.py $W > $D/kinds2.txt
$P $D/map18.py $W $S/sn-clock/au/BE18.npy > $D/map18.txt; $P $D/stretch18.py $W > $D/stretch18.txt; $P $D/check18.py $W > $D/check18.txt
$P $D/extra.py $W; $T $D/seek.py $W/e $W/x $W/x/r.npz; $P $D/judge.py $W/c $W/e $W/x $W/x/r.npz > $D/table_318834.txt
ln -sf c.bin $W/n.bin; awk -F"\t" '$6!="program-files" && $6!="lockright" && $2>=100000 && $2!=90001' $W/c.tsv > $W/n.tsv; $P analysis/program-files/gsm.py $W/n $S/lockright/work/LOCK.f32 analysis/season15/inputs/noise.pkl $W/gsm.tsv   # gsm.txt: the best of each; run in two parts
# lock7785.py wants the same list as $W/n2.tsv
