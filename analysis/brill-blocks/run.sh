# Written afterwards from the steps taken one by one; NOT run from start to finish. From the project folder: bash analysis/brill-blocks/run.sh WORK PYTHON SPEECHPYTHON
# WORK holds brill.f32 (ffmpeg -i "one-offs/second-channel/♐BRILL 49999-D9X9r2QYFlc.webm" -map 0:a:0 -f f32le) and lib.dll (jfxwebkit.dll of Java 8u66, 64-bit; analysis/mnat-files/files.txt). 3 GB of memory, 1 GB of disk, about 40 minutes.
export OMP_NUM_THREADS=1; D=analysis/brill-blocks; p(){ nice $2 -B $D/$1.py "${@:4}" > $D/$3.txt; }; W=$1
for s in library equal scores map check_map; do p $s $2 $s $W; done; for s in layers rates side; do p $s $2 $s $W; done; p why $2 why; p smap $2 smap $W; p map_control $2 map_control $W; p joins $2 joins $W
grep '^RUN' $D/check_map.txt > $D/map_runs.txt; p judge $2 judge $W; p map2 $2 map3 $W; p judge $2 judge2 $W          # map2.txt: map2.py with jump 25 and all places
p restore $2 restore $W; p readings $2 readings; p voice $2 voice_noise $W; nice $2 -B analysis/voice-hunt/slots49999.py $W/voice.wav analysis/voice-hunt/inputs/voice-reading-16k.npy viewer/review/segments.json > $D/voice.txt
p after $2 after $W; p speech $3 speech $W analysis/voice-hunt/inputs/voice-reading-16k.npy; nice $2 -B $D/picture.py $D/map.png; nice $2 -B $D/mp3.py $W
# ssearch.py, ssearch2.py, sdense.py: WORK NAME FILE, the search of S in whole libraries
