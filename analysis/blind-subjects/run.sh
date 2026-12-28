# nice sh analysis/blind-subjects/run.sh PY WORK    (project folder; PY has numpy, scipy, Pillow; WORK is a new folder)
# 1. free pictures; the search can return others today: sources.tsv has the page of each one used, chosen.tsv its file name
python3 -I analysis/blind-subjects/fetch.py analysis/blind-subjects/known.tsv "$2/raw" 5 640
# 2. level of the damage beside the composites, then the viewers' folders set1 to set3 and key.tsv
"$1" -B analysis/blind-subjects/build.py "$2" level > analysis/blind-subjects/level.txt
"$1" -B analysis/blind-subjects/build.py "$2" write
# 3. by hand: instructions.txt into each folder, one viewer for each folder, answers into answers/, judgements into judged.tsv
# 4. shares and gate
cd analysis/blind-subjects && "$1" -B score.py > stage1.txt
