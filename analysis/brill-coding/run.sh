# bash run.sh PYTHON TMP : everything again, in this folder. PYTHON needs numpy, matplotlib, Pillow; TMP is an empty folder with at least 1 GB free. About 45 minutes on a busy machine, mostly decoding.
# The videos are read from the paths in ../videos.csv. No step uses the internet.
PY="nice $1 -B"; T=$2; R=../..; export OMP_NUM_THREADS=1; set -e
python3 -I -c "import csv,sys; V=list(csv.DictReader(open('../videos.csv',encoding='utf-8'))); open(sys.argv[1]+'/list.txt','w').write(''.join(v['path']+'\n' for v in V)); B=sorted((int(v['number']),v['path'],v['char']) for v in V if v['series']=='brill'); open(sys.argv[1]+'/brill.txt','w').write(''.join(p+'\n' for _,p,_ in B)); open(sys.argv[1]+'/brill.tsv','w').write(''.join('%d\t%s\n'%(n,c) for n,_,c in B))" $T
nice python3 -I fields.py $T/list.txt $T/all.tsv; nice python3 -I steps.py $T/all.tsv ../videos.csv > steps.txt
# not-mp4.txt: one ffprobe line for each file that is not a whole MP4
#   ffprobe -v error -show_entries format=format_name,duration:format_tags=encoder:stream=codec_name,profile,level,sample_rate,channels,avg_frame_rate,width,has_b_frames:stream_tags -of compact=p=0:nk=0 FILE
nice python3 -I times.py $T/all.tsv ../videos.csv not-mp4.txt > times.txt
find $R/one-offs $R/archive-org/unfavorablesemicircle_201912/youtube2 $R/archive-org/unfavorable-semicircle-archive/extracted $R/stabilitory* $R/brine -type f \( -name '*.mp4' -o -name '*.webm' -o -name '*.mkv' \) | grep -vi twitter | sort > $T/others.list; nice python3 -I others.py $T/others.list > others.txt
# the last hundred BRILL videos: format 18 from the RAR, VP8 from youtube2
nice 7z x -y -bso0 -bsp0 -mmt=1 -o$T/rar $R/archive-org/unfavorable-semicircle-archive/*.rar '-ir!*/BRILL series/♐ BRILL *'
find $T/rar -name '*.mp4' | sort > $T/last.txt; find $R/archive-org/unfavorablesemicircle_201912/youtube2 -name '*BRILL *.webm' | sort > $T/webm.txt
for k in last webm; do sed 's/.*BRILL \([0-9]*\).*/\1/' $T/$k.txt > $T/$k.num; $PY decode.py $T/$k.txt $T/$k.npz 0 1; done
nice python3 -I fields.py $T/last.txt $T/last.tsv; sed "s/^[^\t]*♐ /♐ /" $T/last.tsv > last-hundred-fields.tsv
$PY decode.py $T/brill.txt $T/b0.npz 0 2 & $PY decode.py $T/brill.txt $T/b1.npz 1 2; wait
$PY content.py $T > content.txt; $PY picture.py $T > picture.txt; $PY error.py $T > error.txt; $PY survive.py $T > survive.txt
