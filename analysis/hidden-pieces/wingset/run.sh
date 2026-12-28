# As run on 26-27 December 2026 (C and D were split in two for speed; see CHECKS.txt and finish.sh)
export CUDA_VISIBLE_DEVICES=""; PY="nice python3 -B"; cd "$(dirname "$0")"
$PY make.py; $PY run.py A > A.txt; $PY run.py B > B.txt; $PY run.py D > D.txt
$PY run.py LIST | tr '\n' '\0' | xargs -0 $PY ../../../analysis/hidden-pieces/lead_check2.py > C.txt
$PY length.py one-offs/wingset one-offs/retio made/J_harvest made/J_wingset; $PY extra.py > extra.txt
$PY ../../../analysis/hidden-pieces/lead_check2.py made2/*.webm > C-made2.txt
