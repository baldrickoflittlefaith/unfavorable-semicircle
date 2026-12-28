# Repeats everything, one job at a time (hours on a busy machine). From the project folder:  sh analysis/dual-lock/run.sh OUTFOLDER
ulimit -v 4000000; O=$1; A=analysis/dual-lock; mkdir -p "$O"
nice python3 $A/walls.py "$O/walls.tsv"
nice python3 $A/stretch.py "$O/stretch.tsv"
nice python3 $A/stretch.py "$O/stretch-planted.tsv" planted
nice python3 $A/stretch.py "$O/stretch-planted-all.tsv" planted-all
nice python3 $A/search.py "$O/main.tsv" main 5
nice python3 $A/search.py "$O/planted.tsv" planted 5
nice python3 $A/search.py "$O/planted-hard.tsv" planted-hard 5
nice python3 $A/reverse.py "$O/main.tsv" "$O/reverse.tsv"
nice python3 $A/reverse.py "$O/planted-hard.tsv" "$O/reverse-planted.tsv" planted
nice python3 $A/summary.py "$O" > "$O/summary.txt"
nice python3 $A/figures.py "$O"
nice python3 $A/golden.py > "$O/golden.txt"; nice python3 $A/golden_where.py > "$O/golden-where.txt"
