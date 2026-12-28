# The whole test. From the project folder: bash analysis/revi-layers/run.sh WORK PYTHON     (WORK: an empty folder with 3 GB free)
# Written afterwards from the commands used one by one; not itself run from start to finish. Peak memory 1.3 GB (search.py).
W=$1; D=analysis/revi-layers; v="nice $2 -B"; ulimit -v 6000000; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
bash $D/decode.sh $W; for c in 0 1; do ffmpeg -v error -nostdin -y -i sources/web-finds/youtube-reuploads/UY7M225eQ8A.mp4 -map 0:a:0 -af "pan=mono|c0=c$c" -ar 44100 -f f32le $W/yt_$c.f32; done
$v $D/heights.py $W revi yt_0 yt_1 yt_0+yt_1 yt_0-yt_1 > $D/heights.txt; for n in revi yt_0 yt_1; do $v $D/clock.py $W $n 44100 0; done > $D/clock.txt
$v $D/shares.py $W > $D/shares.txt; $v $D/channels.py $W > $D/channels.txt; $v $D/own_test.py $W > $D/own_test.txt; $v $D/second_route.py > $D/second_route.txt; $v $D/stretches.py $W > $D/stretches.txt
$v $D/search.py $W analysis/depth-elsewhere/list.tsv $W/search_out.tsv     # search.txt is a summary of this table
$v $D/figure.py $W $D/layers.png; bash $D/excerpts.sh
# side checks: samples of 20 s of RESET STRANGE YD (60, 1200, 2400, 3600, 5000 s) and BROTHER 3 (0, 120, 240 s) cut from the decoded files, then heights.py and clock.py on each
