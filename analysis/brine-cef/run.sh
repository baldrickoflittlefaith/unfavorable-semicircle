#!/bin/sh
# run.sh BYTES MP4FOLDER LIBCEF2029 SHOTCUT_WEBKIT NUGET OBS ADOBE PYTHON TORCHPYTHON   (BYTES: folder b of analysis/brine-rows/run.sh; files.txt says where the libraries are). Run in this folder. Written afterwards; not run from start to finish.
python3 -I -B peinfo.py "$3" "$5" "$6" "$7"
"$8" -B cheap.py "$2" "$5" "$6" "$7" "$3" > cheap.txt
"$9" -B ../brine-rows/whole.py "$1" "$3" 4096 4096 all > whole4096.txt
"$8" -B ../brine-rows/table.py "$1" "$3" > table.txt
"$8" -B line.py "$1" "$3" "$4" "$5" "$6" "$7" > line.txt
"$8" -B figure.py line.txt brine-libcef-place.png
