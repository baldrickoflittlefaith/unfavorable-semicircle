# The other steps, from the folder analysis/bring-place. made.py, control.py: before run.sh. The rest: after it.
PY="${PY:-python3} -B"; export OMP_NUM_THREADS=1
nice $PY made.py filters > made-filters.txt; nice $PY control.py 1.5 6 > control.txt; nice $PY made.py limits 1.5 6 > made-limits.txt; nice $PY made_soft.py > made-soft.txt
sh run.sh
nice $PY marks_all.py > marks.txt; nice $PY leads.py > leads.txt; nice $PY water_lead.py > water_lead.txt; nice $PY figure.py
