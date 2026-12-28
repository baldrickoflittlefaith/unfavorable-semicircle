"Step 0 of test 1: known results of the old run, with the old functions unchanged.   nice PY -B analysis/rerun-pictures/t1_repeat.py > analysis/rerun-pictures/t1_repeat.txt"
import sys; sys.path.insert(0, "analysis/dithering")
from methods import *
for k in ("GOLDEN BL", "HARVEST TL even", "JALVINSACH"): report(k, *run(P[k]))
