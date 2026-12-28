#!/bin/sh
# run.sh BROAD.npy WORK PY TORCH : the steps that name the source, from the project folder. Written afterwards; not run from start to finish. BROAD.npy: see analysis/hull-broad-bytes. WORK: empty folder. PY: python with numpy, scipy; TORCH: python with torch. 7z is needed. Nothing is run or installed.
N=$1; W=$2; P="nice $3 -B"; T="nice $4 -B"; D=analysis/broad-program
curl -sL -A curl -o $W/vs.iso https://download.microsoft.com/download/A/F/1/AF128362-A6A8-4DB3-A39A-C348086472CC/VS2013_RTM_PRO_ENU.iso
7z e -o$W/in $W/vs.iso packages/Silverlight/5.0_DRT/Silverlight_Developer.exe packages/Silverlight/5.0_SDK/silverlight_sdk.cab
python3 -I $D/unpack.py $W/in $W/x; F=$(find $W/x -type d -name PCW_CAB_Silver_)
$P $D/before.py $N > $D/before.txt                                  # what stands before the manifest
python3 -I $D/pair.py $W/x                                          # the one file with both conditions
$P $D/around.py $N $F/silverlightconfigurationuiDLL 843864 3197.95484 1024 1800 > $D/end2.txt
$P $D/digest.py $N $W/x > $D/digest.txt                             # used here with all other signed files held
$T $D/one.py $N $F/coreDLL .5 > $W/a.txt; python3 -I $D/lines.py $W/a.txt     # version 5.1.20513.0
$T $D/one.py $N "$(find $W/x -name agcore.dll)" .5 > $W/b.txt; python3 -I $D/lines.py $W/b.txt   # version 5.0.61118.0
$T $D/cover.py $N $D/cover.tsv $F > $D/cover.txt; $T $D/cover.py $N $W/back.tsv $F back
# on the way: utf16.py, strings.py, ascii.py, start.py, seek512.py, signature.py (heads of the files)
