#!/bin/sh
# run.sh WORK PYTHON TORCHPYTHON SHOTCUT_WEBKIT LIBCEF OFFICIAL_WEBKIT   (files.txt says where the libraries are). Run in this folder. Written afterwards; not run from start to finish.
W=$1 P=$2 T=$3 S=$4 C=$5 Q=$6
$P -B sound.py $W/mp4 ../../archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*.mp4
$P -B learn.py $W/mp4 $Q $W/filter.npy        # the filter from sound to bytes, from BRINE 0's Web Inspector
$P -B bytes.py $W/mp4 $W/filter.npy $W/b
$P -B rows.py $W/b/12.npy
$P -I -B runs.py $S $C $Q > runs.txt          # step 2: repeats alone
$P -B follow.py $W/b $S $C $Q                 # step 3: the mean rows
$P -B steps.py $W/b $S > steps.txt
$P -B place.py $W/b $S > place.txt
$T -B whole.py $W/b $S 4096 4096 all $W/w4096_shotcut.npy
$T -B whole.py $W/b $C 256 1024 all $W/w256_cef.npy
$P -B parts.py $W/w256_cef.npy > parts.txt
$P -B table.py $W/b $S $C > table.txt
$P -B compiler.py $W/b $Q > compiler.txt
$P -B figure.py $W/b $S brine-two-libraries.png
